// FastReplay: the token-based replay of FastTokenBasedReplay (src/FastTokenBasedReplay: calculate_fitness and
// calculate_precision, without prefix or suffix caching) on a Petri net of numbered places and transitions, with the
// same scores to the last bit.
//
// The algorithm is the library's, step by step and in the same order; only the way it is stored differs. The library
// keeps names as strings, finds a place or transition by scanning every one of them, scans every arc to see whether a
// transition can fire, copies the whole net (all its strings) for each try to enable a transition with silent
// transitions, and keeps markings as string maps. Here places and transitions are numbers, each transition has its
// input and output places, a marking is a vector of token counts, and a try copies only that vector. What the result
// depends on is kept as the library has it:
//   - the silent paths between places (get_places_shortest_path_by_hidden): the same depth-first search from every
//     place, over the arcs in their order, keeping a path only when it is strictly shorter, to depth 50;
//   - the candidate silent sequences of a try: from every place with a token too many (lambda) to every place
//     missing one (delta), both in the order of the place names (std::set<std::string>), kept in a set ordered by
//     length only, so of the sequences of one length only the first is kept; tried shortest first;
//   - 10 passes to enable a transition, 3 to reach the final marking; a sequence fired as far as it goes;
//   - the visible transitions eventually enabled (precision): the transitions in their order, each with the first
//     marking it was found enabled in, at most 100 of them;
//   - the escaping edges against the log's prefixes, kept as the library keeps them (strings "a,b," with the
//     activities and a comma, so activities with commas are treated as it treats them);
//   - a silent transition is one whose name starts with "tau"; the initial marking is one token in the place named
//     "source", the final marking one in "sink";
//   - every count (missing, remaining, produced, consumed, escaping, allowed) and both formulas.
// The library caches (by marking: the silent sequence that enables a transition, the visible transitions eventually
// enabled) only spare work that gives the same answer each time; here they are kept per call too.
//
// Nets it does not reproduce are marked unsupported (Net.supported is False, Net.reason says why) and the caller uses
// the library: two transitions or two places with one name, a place and a transition with one name, an arc between
// two places or two transitions, no place "source" or "sink". The library's errors are raised with its messages
// ("Transition not found: X", a place left with too few tokens).
#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

#include <algorithm>
#include <cstdint>
#include <set>
#include <stdexcept>
#include <string>
#include <tuple>
#include <unordered_map>
#include <utility>
#include <vector>

namespace py = pybind11;

namespace {

const int MAX_REC_DEPTH = 50;        // get_places_shortest_path_by_hidden(net, 50)
const int ENABLE_PASSES = 10;        // attempt_to_make_transition_enabled_by_firing_silent_transitions
const int FINAL_PASSES = 3;          // attempt_to_reach_final_marking_by_firing_silent_transitions
const size_t EVENTUALLY_MAX = 100;   // PetriNet::get_visible_transitions_eventually_enabled

using Tokens = std::vector<int32_t>;

struct TokensHash {
    size_t operator()(const Tokens& v) const noexcept {
        uint64_t h = 1469598103934665603ULL;
        for (int32_t x : v) {
            h ^= static_cast<uint64_t>(static_cast<uint32_t>(x)) + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2);
        }
        return static_cast<size_t>(h);
    }
};

// ------------------------------------------------------------------------------------------------ the log
struct Log {
    std::vector<std::vector<std::string>> traces;   // every trace's activities, in the log's order
    // the distinct traces (Trace == compares the activities only), in the order they first occur, and how often
    std::vector<int> unique_of;                      // trace -> index of its distinct trace
    std::vector<int> first;                          // distinct trace -> its first trace
    std::vector<int> counts;
    // every string that can be compared with a transition name (activities and "", the end of a trace) -> id
    std::unordered_map<std::string, int> name_id;
    std::vector<std::vector<int>> acts;              // distinct trace -> its activities as ids
    // precision (compute_prefixes): the next activities after each prefix, sorted ids; distinct trace and position
    // -> index of its prefix's set
    std::vector<std::vector<int>> next_sets;
    std::vector<std::vector<int>> prefix_set;
    bool empty_trace = false;                        // the library's compute_prefixes reads events[0] of each trace

    explicit Log(const std::vector<std::vector<std::string>>& ts) : traces(ts) {
        std::unordered_map<std::string, int> seen;   // the activity sequence, joined with a separator byte
        unique_of.reserve(traces.size());
        for (size_t i = 0; i < traces.size(); ++i) {
            std::string key;
            for (const auto& a : traces[i]) {
                key += a;
                key.push_back('\x1f');
                key += std::to_string(a.size());   // keeps ["a,b"] and ["a", "b"] apart whatever the bytes
                key.push_back('\x1e');
            }
            auto it = seen.find(key);
            if (it == seen.end()) {
                int u = static_cast<int>(first.size());
                seen.emplace(std::move(key), u);
                first.push_back(static_cast<int>(i));
                counts.push_back(1);
                unique_of.push_back(u);
            } else {
                counts[it->second] += 1;
                unique_of.push_back(it->second);
            }
            if (traces[i].empty()) empty_trace = true;
        }
        id_of("");
        acts.resize(first.size());
        for (size_t u = 0; u < first.size(); ++u) {
            for (const auto& a : traces[first[u]]) acts[u].push_back(id_of(a));
        }
        if (empty_trace) return;   // precision is left to the library (its compute_prefixes is undefined there)
        // compute_prefixes over every trace (duplicates add nothing)
        std::unordered_map<std::string, std::set<std::string>> prefixes;
        for (const auto& t : traces) {
            std::string prefix;
            prefixes[prefix].insert(t[0]);
            for (size_t i = 0; i < t.size(); ++i) {
                std::string next = (i + 1 < t.size()) ? t[i + 1] : "";
                prefix += t[i] + ",";
                prefixes[prefix].insert(next);
            }
        }
        std::unordered_map<std::string, int> set_index;
        prefix_set.resize(first.size());
        for (size_t u = 0; u < first.size(); ++u) {
            const auto& t = traces[first[u]];
            std::string prefix;
            for (size_t i = 0; i < t.size(); ++i) {   // the prefix before event i
                auto it = set_index.find(prefix);
                if (it == set_index.end()) {
                    std::vector<int> ids;
                    for (const auto& s : prefixes[prefix]) ids.push_back(id_of(s));
                    std::sort(ids.begin(), ids.end());
                    it = set_index.emplace(prefix, static_cast<int>(next_sets.size())).first;
                    next_sets.push_back(std::move(ids));
                }
                prefix_set[u].push_back(it->second);
                prefix += t[i] + ",";
            }
        }
    }

    int id_of(const std::string& s) {
        auto it = name_id.find(s);
        if (it != name_id.end()) return it->second;
        int id = static_cast<int>(name_id.size());
        name_id.emplace(s, id);
        return id;
    }

    int find(const std::string& s) const {
        auto it = name_id.find(s);
        return it == name_id.end() ? -1 : it->second;
    }

    size_t size() const { return traces.size(); }
};

// ------------------------------------------------------------------------------------------------ the net
struct Net {
    int P = 0, T = 0;
    std::vector<std::string> pname, tname;
    std::vector<char> silent;
    std::vector<int> prank;                          // the place's position in name order
    std::vector<int> by_name;                        // the places in name order
    std::vector<std::vector<int>> tin;               // input places of each transition, in arc order (with repeats)
    std::vector<std::vector<std::pair<int, int>>> tfire;   // each transition's arcs in arc order: (place, -1 / +1)
    std::vector<std::vector<int>> tout;              // output places in arc order
    std::vector<std::vector<int>> pout;              // transitions after each place, in arc order
    std::vector<int> n_in, n_out;                    // arcs into / out of each transition
    std::vector<int> target_count;                   // per place: how many input arcs of a transition (scratch)
    std::unordered_map<std::string, int> tindex;
    int source = -1, sink = -1;
    bool supported = true;
    std::string reason;

    Net(const std::vector<std::string>& places, const std::vector<std::string>& transitions,
        const std::vector<int>& arc_src, const std::vector<int>& arc_dst)
        : P(static_cast<int>(places.size())), T(static_cast<int>(transitions.size())), pname(places),
          tname(transitions) {
        std::unordered_map<std::string, int> pindex;
        for (int p = 0; p < P; ++p) {
            if (!pindex.emplace(pname[p], p).second) { unsupported("two places named " + pname[p]); return; }
        }
        for (int t = 0; t < T; ++t) {
            if (!tindex.emplace(tname[t], t).second) { unsupported("two transitions named " + tname[t]); return; }
            if (pindex.count(tname[t])) { unsupported("a place and a transition named " + tname[t]); return; }
        }
        auto s = pindex.find("source"), k = pindex.find("sink");
        if (s == pindex.end() || k == pindex.end()) { unsupported("no place source or sink"); return; }
        source = s->second;
        sink = k->second;
        if (arc_src.size() != arc_dst.size()) throw std::invalid_argument("arc_src and arc_dst differ in length");
        silent.resize(T);
        for (int t = 0; t < T; ++t) silent[t] = tname[t].rfind("tau", 0) == 0;
        std::vector<int> order(P);
        for (int p = 0; p < P; ++p) order[p] = p;
        std::sort(order.begin(), order.end(), [&](int a, int b) { return pname[a] < pname[b]; });
        prank.resize(P);
        for (int i = 0; i < P; ++i) prank[order[i]] = i;
        by_name = order;
        tin.resize(T);
        tout.resize(T);
        tfire.resize(T);
        pout.resize(P);
        n_in.assign(T, 0);
        n_out.assign(T, 0);
        for (size_t a = 0; a < arc_src.size(); ++a) {
            int x = arc_src[a], y = arc_dst[a];
            if (x >= P || y >= P || -x - 1 >= T || -y - 1 >= T) throw std::invalid_argument("arc end out of range");
            if (x >= 0 && y < 0) {   // place -> transition
                int t = -y - 1;
                tin[t].push_back(x);
                tfire[t].emplace_back(x, -1);
                pout[x].push_back(t);
                n_in[t] += 1;
            } else if (x < 0 && y >= 0) {   // transition -> place
                int t = -x - 1;
                tout[t].push_back(y);
                tfire[t].emplace_back(y, +1);
                n_out[t] += 1;
            } else {
                { unsupported("an arc between two places or two transitions"); return; }
            }
        }
        target_count.assign(P, 0);
    }

    void unsupported(const std::string& why) {
        supported = false;
        reason = why;
    }

    bool can_fire(const Tokens& m, int t) const {
        for (int p : tin[t]) {
            if (m[p] < 1) return false;
        }
        return true;
    }

    // PetriNet::fire_transition: the arcs in their order; Place::remove_tokens refuses to go below zero
    void fire(Tokens& m, int t) const {
        for (const auto& [p, d] : tfire[t]) {
            if (d < 0) {
                if (m[p] - 1 < 0) {
                    throw std::runtime_error("Cannot remove 1 tokens from place '" + pname[p] + "' (tokens = " +
                                             std::to_string(m[p]) + ")");
                }
                m[p] -= 1;
            } else {
                m[p] += 1;
            }
        }
    }

    Tokens initial() const {
        Tokens m(P, 0);
        m[source] = 1;
        return m;
    }
};

// ------------------------------------------------------------------------------------------------ one replay
struct Enable {   // the outcome of a try to enable a transition (or reach the final marking) from a marking
    bool reachable = false;
    Tokens after;
    int consumed = 0, produced = 0;
};

struct Replay {
    const Net& net;
    const Log& log;
    // the silent paths: place -> place -> transitions (get_places_shortest_path_by_hidden)
    std::vector<std::vector<int>> paths;
    std::vector<char> has_path;
    std::vector<std::unordered_map<Tokens, Enable, TokensHash>> enable_cache;   // per transition, by marking
    std::unordered_map<Tokens, Enable, TokensHash> final_cache;
    std::unordered_map<Tokens, std::vector<int>, TokensHash> visible_cache;
    std::vector<int> act_transition;   // log name id -> transition (or -1)
    std::vector<int> tname_id;         // transition -> log name id (or -1)
    // scratch space of attempt()
    mutable std::vector<int> target_, lambda_, delta_;
    mutable std::vector<const std::vector<int>*> seqs_;

    Replay(const Net& n, const Log& l) : net(n), log(l) {
        const int P = net.P;
        paths.assign(static_cast<size_t>(P) * P, {});
        has_path.assign(static_cast<size_t>(P) * P, 0);
        std::vector<int> start;
        for (int p = 0; p < P; ++p) dfs(p, p, start, 0);
        enable_cache.resize(net.T);
        target_.assign(P, 0);
        act_transition.assign(log.name_id.size(), -1);
        tname_id.assign(net.T, -1);
        for (int t = 0; t < net.T; ++t) {
            int id = log.find(net.tname[t]);
            tname_id[t] = id;
            if (id >= 0) act_transition[id] = t;
        }
    }

    void dfs(int populate, int current, const std::vector<int>& actual, int depth) {
        if (depth > MAX_REC_DEPTH) return;
        const int P = net.P;
        for (int t : net.pout[current]) {
            if (!net.silent[t]) continue;
            for (int q : net.tout[t]) {
                size_t k = static_cast<size_t>(populate) * P + q;
                if (!has_path[k] || actual.size() + 1 < paths[k].size()) {
                    std::vector<int> next;   // a copy: the stored path can change during the search below
                    next.reserve(actual.size() + 1);
                    next.assign(actual.begin(), actual.end());
                    next.push_back(t);
                    paths[k] = next;
                    has_path[k] = 1;
                    dfs(populate, q, next, depth + 1);
                }
            }
        }
    }

    // get_possible_firing_sequences: lambda x delta in name order; one sequence per length (the first); by length
    void candidates(const std::vector<int>& lambda, const std::vector<int>& delta,
                    std::vector<const std::vector<int>*>& out) const {
        out.clear();
        const int P = net.P;
        for (int l : lambda) {
            for (int d : delta) {
                size_t k = static_cast<size_t>(l) * P + d;
                if (!has_path[k]) continue;
                const auto* seq = &paths[k];
                bool same = false;
                for (const auto* o : out) {
                    if (o->size() == seq->size()) {
                        same = true;
                        break;
                    }
                }
                if (!same) out.push_back(seq);
            }
        }
        std::sort(out.begin(), out.end(), [](const std::vector<int>* a, const std::vector<int>* b) {
            return a->size() < b->size();
        });
    }

    // the delta and lambda sets against a target marking given as counts per place (zero elsewhere), in name order
    void sets(const Tokens& m, const std::vector<int>& target, std::vector<int>& lambda,
              std::vector<int>& delta) const {
        lambda.clear();
        delta.clear();
        for (int p : net.by_name) {
            if (target[p] > 0 && m[p] < target[p]) delta.push_back(p);
            if (m[p] > 0 && (target[p] == 0 || m[p] > target[p])) lambda.push_back(p);
        }
    }

    // PetriNet::partially_fire_transition_sequence on a copy: as far as the sequence goes
    int partially_fire(Tokens& m, const std::vector<int>& seq, int& consumed, int& produced) const {
        int fired = 0;
        for (int t : seq) {
            if (!net.can_fire(m, t)) break;
            net.fire(m, t);
            consumed += net.n_in[t];
            produced += net.n_out[t];
            ++fired;
        }
        return fired;
    }

    // attempt_to_make_transition_enabled_by_firing_silent_transitions (goal >= 0) and
    // attempt_to_reach_final_marking_by_firing_silent_transitions (goal = -1)
    Enable attempt(const Tokens& start, int goal) const {
        Enable out;
        Tokens m = start;
        std::vector<int>& target = target_;   // zero everywhere between calls
        if (goal >= 0) {
            for (int p : net.tin[goal]) target[p] += 1;   // get_marking_enabling_transition: 1 per input arc
        } else {
            target[net.sink] = 1;
        }
        struct Reset {   // the target back to zero however the try ends
            std::vector<int>& target;
            const Net& net;
            int goal;
            ~Reset() {
                if (goal >= 0) {
                    for (int p : net.tin[goal]) target[p] = 0;
                } else {
                    target[net.sink] = 0;
                }
            }
        } reset{target, net, goal};
        std::vector<int>& lambda = lambda_;
        std::vector<int>& delta = delta_;
        std::vector<const std::vector<int>*>& seqs = seqs_;
        sets(m, target, lambda, delta);
        candidates(lambda, delta, seqs);
        int consumed = 0, produced = 0;
        const int passes = goal >= 0 ? ENABLE_PASSES : FINAL_PASSES;
        int pass = 0;
        while (!delta.empty()) {
            bool fired_any = false;
            for (const auto* seq : seqs) {
                if (partially_fire(m, *seq, consumed, produced) == 0) continue;
                fired_any = true;
                bool done = goal >= 0 ? net.can_fire(m, goal) : m[net.sink] >= 1;
                if (done) {
                    out.reachable = true;
                    out.after = std::move(m);
                    out.consumed = consumed;
                    out.produced = produced;
                    return out;
                }
                sets(m, target, lambda, delta);
                candidates(lambda, delta, seqs);
                break;
            }
            ++pass;
            if (pass >= passes) break;
            if (!fired_any) break;   // nothing fired: every further pass is the same
        }
        return out;
    }

    const Enable& enable(const Tokens& m, int t) {
        auto& cache = enable_cache[t];
        auto it = cache.find(m);
        if (it != cache.end()) return it->second;
        return cache.emplace(m, attempt(m, t)).first->second;
    }

    const Enable& reach_final(const Tokens& m) {
        auto it = final_cache.find(m);
        if (it != final_cache.end()) return it->second;
        return final_cache.emplace(m, attempt(m, -1)).first->second;
    }

    int transition_of(int unique_trace, size_t i) const {
        int id = log.acts[unique_trace][i];
        int t = act_transition[id];
        if (t < 0) throw std::runtime_error("Transition not found: " + log.traces[log.first[unique_trace]][i]);
        return t;
    }

    // replay_trace_without_caching: (missing, remaining, produced, consumed)
    std::tuple<int, int, int, int> fitness_trace(int u) {
        int missing = 0, consumed = 0, produced = 0;
        produced += 1;   // the initial marking's token
        Tokens m = net.initial();
        const auto& acts = log.acts[u];
        for (size_t i = 0; i < acts.size(); ++i) {
            int t = transition_of(u, i);
            if (!net.can_fire(m, t)) {
                const Enable& e = enable(m, t);
                if (e.reachable) {
                    m = e.after;
                    consumed += e.consumed;
                    produced += e.produced;
                }
            }
            if (!net.can_fire(m, t)) {
                for (int p : net.tin[t]) {
                    if (m[p] == 0) {
                        m[p] += 1;
                        missing += 1;
                    }
                }
            }
            if (!net.can_fire(m, t)) {
                throw std::runtime_error("Transition cannot be fired: " + log.traces[log.first[u]][i]);
            }
            net.fire(m, t);
            consumed += net.n_in[t];
            produced += net.n_out[t];
        }
        consumed += 1;   // the final marking's token
        // finalize_tokens
        if (m[net.sink] < 1) {
            const Enable& e = reach_final(m);
            if (e.reachable) {
                m = e.after;
                consumed += e.consumed;
                produced += e.produced;
            }
            if (m[net.sink] < 1) {
                missing += 1 - m[net.sink];
                m[net.sink] = 1;
            }
        }
        uint32_t total = 0;
        for (int32_t x : m) total += static_cast<uint32_t>(x);
        int32_t remaining = static_cast<int32_t>(total - 1u);
        return {missing, remaining, produced, consumed};
    }

    double fitness() {
        int total_missing = 0, total_remaining = 0, total_produced = 0, total_consumed = 0;
        for (size_t i = 0; i < log.size(); ++i) {
            // the distinct traces in the order they first occur: the same first error as the library
            int u = log.unique_of[i];
            if (log.first[u] != static_cast<int>(i)) continue;
            auto [mi, re, pr, co] = fitness_trace(u);
            int c = log.counts[u];
            total_missing += mi * c;
            total_remaining += re * c;
            total_produced += pr * c;
            total_consumed += co * c;
        }
        return 0.5 * (1 - (static_cast<double>(total_missing) / total_consumed)) +
               0.5 * (1 - (static_cast<double>(total_remaining) / total_produced));
    }

    // PetriNet::get_visible_transitions_eventually_enabled from marking m: the visible transitions found
    const std::vector<int>& visible(const Tokens& m) {
        auto it = visible_cache.find(m);
        if (it != visible_cache.end()) return it->second;
        const int T = net.T;
        std::vector<int> found;              // transitions in the order found
        std::vector<int> marking_of(T, -1);  // the marking each was first found enabled in
        std::vector<Tokens> markings{m};
        for (int t = 0; t < T; ++t) {
            if (net.can_fire(m, t)) {
                found.push_back(t);
                marking_of[t] = 0;
            }
        }
        std::vector<int> out;
        for (size_t i = 0; i < found.size(); ++i) {
            if (i >= EVENTUALLY_MAX) break;
            int t = found[i];
            if (!net.silent[t]) {
                out.push_back(t);
                continue;
            }
            Tokens next = markings[marking_of[t]];
            if (!net.can_fire(next, t)) continue;
            net.fire(next, t);
            int index = -1;
            for (int t2 = 0; t2 < T; ++t2) {
                if (marking_of[t2] >= 0 || !net.can_fire(next, t2)) continue;
                if (index < 0) {
                    index = static_cast<int>(markings.size());
                    markings.push_back(next);
                }
                found.push_back(t2);
                marking_of[t2] = index;
            }
        }
        return visible_cache.emplace(m, std::move(out)).first->second;
    }

    // replay_trace_precision: (escaping edges, allowed tasks)
    std::pair<int32_t, int32_t> precision_trace(int u) {
        int32_t escaped = 0, allowed = 0;
        Tokens m = net.initial();
        const auto& acts = log.acts[u];
        for (size_t i = 0; i < acts.size(); ++i) {
            int t = transition_of(u, i);
            const std::vector<int>& vis = visible(m);
            allowed += static_cast<int32_t>(vis.size());
            const std::vector<int>& next = log.next_sets[log.prefix_set[u][i]];
            for (int v : vis) {
                int id = tname_id[v];
                if (id < 0 || !std::binary_search(next.begin(), next.end(), id)) escaped += 1;
            }
            if (!net.can_fire(m, t)) {
                const Enable& e = enable(m, t);
                if (e.reachable) m = e.after;
            }
            if (net.can_fire(m, t)) {
                net.fire(m, t);
            } else {
                break;
            }
        }
        return {escaped, allowed};
    }

    double precision() {
        int32_t total_escaped = 0, total_allowed = 0;
        for (size_t i = 0; i < log.size(); ++i) {
            int u = log.unique_of[i];
            if (log.first[u] != static_cast<int>(i)) continue;
            auto [ee, at] = precision_trace(u);
            total_escaped += ee * log.counts[u];
            total_allowed += at * log.counts[u];
        }
        if (total_allowed == 0) return 0.0;
        return 1.0 - static_cast<double>(total_escaped) / static_cast<double>(total_allowed);
    }
};

void require(const Net& net) {
    if (!net.supported) throw std::invalid_argument("FastReplay cannot replay this net (" + net.reason + ")");
}

}  // namespace

PYBIND11_MODULE(_core, m) {
    m.doc() = "The token-based replay of FastTokenBasedReplay on a numbered Petri net: the same scores, faster.";

    py::class_<Log>(m, "Log")
        .def(py::init<const std::vector<std::vector<std::string>>&>(), py::arg("traces"),
             "An event log from its traces' activity sequences.")
        .def("__len__", &Log::size)
        .def_readonly("empty_trace", &Log::empty_trace);

    py::class_<Net>(m, "Net")
        .def(py::init<const std::vector<std::string>&, const std::vector<std::string>&, const std::vector<int>&,
                      const std::vector<int>&>(),
             py::arg("places"), py::arg("transitions"), py::arg("arc_src"), py::arg("arc_dst"),
             "A Petri net: place names, transition names (silent: starting with 'tau'), and the arcs in order, each "
             "end a place index p >= 0 or a transition -(t + 1). Initial marking: one token in 'source'; final "
             "marking: one in 'sink'.")
        .def_readonly("supported", &Net::supported)
        .def_readonly("reason", &Net::reason);

    m.def(
        "evaluate",
        [](const Log& log, const Net& net, bool want_fitness, bool want_precision) {
            require(net);
            if (want_precision && log.empty_trace) {
                throw std::invalid_argument("FastReplay: the log has an empty trace (precision is left to the library)");
            }
            py::object fit = py::none(), prec = py::none();
            Replay r(net, log);   // the silent paths once for both (the library computes them in each)
            if (want_fitness) fit = py::float_(r.fitness());
            if (want_precision) prec = py::float_(r.precision());
            return py::make_tuple(fit, prec);
        },
        py::arg("log"), py::arg("net"), py::arg("fitness") = true, py::arg("precision") = true,
        "(fitness, precision) of the net on the log: FastTokenBasedReplay.calculate_fitness(log, net, False, False) "
        "and calculate_precision(log, net); None for the one not asked for. Fitness first, so an error comes from "
        "it, as in the library's order.");
}
