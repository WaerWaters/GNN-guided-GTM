from src.EventLog import EventLog
import random


class Filtering:
    """Variant filtering of our version of GTM (filter_eventlog_rates) and the random sample of traces the first
    population is discovered from (filter_eventlog_random)."""

    @staticmethod
    def _variants(eventlog: EventLog):
        """The variants of a log: (most frequent first, frequency of each, one trace of each)."""
        trace_freq, trace_map = {}, {}
        for trace in eventlog.traces:
            key = tuple(event.activity for event in trace.events)
            trace_freq[key] = trace_freq.get(key, 0) + 1
            if trace_freq[key] == 1:
                trace_map[key] = trace
        order = sorted(trace_freq.keys(), key=lambda k: trace_freq[k], reverse=True)
        return order, trace_freq, trace_map

    @staticmethod
    def _coverage_list(order, trace_freq, total_cases, coverage, min_support):
        """Step 1 of the rate rule: the most frequent variants until they cover `coverage` of the cases, each
        covering at least `min_support` of the cases (at least the most frequent variant)."""
        kept, covered = [], 0
        for key in order:
            if covered >= coverage * total_cases or trace_freq[key] < min_support * total_cases:
                break
            kept.append(key)
            covered += trace_freq[key]
        return kept or [order[0]]

    @staticmethod
    def _apply_floor(kept, order, trace_freq, floor):
        """Step 2 of the rate rule: add variants to `kept` (a list, changed in place, and returned) until, for every
        activity, the kept variants cover at least `floor` of the cases in which the activity occurs. Variants are
        added most frequent first. The target floor x cases is not rounded, so for any floor above 0 every activity
        is in at least one kept variant; with floor 0 one variant per activity is still kept."""
        kept_set = set(kept)
        with_activity, activity_cases = {}, {}
        for key in order:
            for activity in set(key):
                with_activity.setdefault(activity, []).append(key)
                activity_cases[activity] = activity_cases.get(activity, 0) + trace_freq[key]
        for activity in sorted(with_activity):
            keys = with_activity[activity]  # most frequent first
            got = sum(trace_freq[k] for k in keys if k in kept_set)
            target = floor * activity_cases[activity]
            present = any(k in kept_set for k in keys)
            for key in keys:
                if present and got >= target:
                    break
                if key not in kept_set:
                    kept.append(key)
                    kept_set.add(key)
                    got += trace_freq[key]
                    present = True
        return kept

    @staticmethod
    def filter_eventlog_rates(eventlog: EventLog, coverage: float, min_support: float, activity_floor: float) -> EventLog:
        """
        The variant filtering of our version of GTM (lines 1-2 of the thesis' pseudo code); every kept variant
        (unique trace) is in the filtered log once.
          1. The most frequent variants, most frequent first, until they cover `coverage` of all cases; only
             variants that each cover at least `min_support` of all cases may be taken (rarer variants count as
             noise), so on logs with a long tail the list stops early.
          2. For every activity: its most frequent variants that are not kept yet are added until the kept variants
             cover at least `activity_floor` of the cases in which the activity occurs. This step wins over step 1
             (it may add variants below min_support), and it keeps every activity in at least one variant.
        """
        order, trace_freq, trace_map = Filtering._variants(eventlog)
        total_cases = len(eventlog.traces)
        kept = Filtering._coverage_list(order, trace_freq, total_cases, coverage, min_support)
        Filtering._apply_floor(kept, order, trace_freq, activity_floor)

        filtered_log = EventLog()
        for key in kept:
            filtered_log.traces.append(trace_map[key])
        filtered_log.set_unique_activities(filtered_log.unique_activities())
        filtered_log.set_eventlog_name(eventlog.name)
        return filtered_log

    @staticmethod
    def filter_eventlog_random(eventlog: EventLog, percentage: float, include_all_activities: bool) -> EventLog:
        """
        Filters an event log to include a random subset of traces.
        
        Parameters:
        -----------
        eventlog : EventLog
            The input event log.
        percentage : float
            The percentage of traces to keep. It can be a fraction (e.g., 0.2 for 20%)
            or a percentage greater than 1 (e.g., 20 for 20%).
        
        Returns:
        --------
        EventLog
            A new EventLog containing a random subset of traces.
        """
        # Convert percentage if provided as a value greater than 1.
        if percentage > 1:
            percentage = percentage / 100.0

        total_traces = len(eventlog.traces)
        # Ensure at least one trace is kept.
        num_to_keep = max(1, int(round(percentage * total_traces)))
        
        # Randomly sample the desired number of traces.
        selected_traces = random.sample(eventlog.traces, num_to_keep)
        
        # Build the filtered event log.
        filtered_log = EventLog()
        filtered_log.traces = selected_traces
        
        # If include_all_activities is True, add all activities to the filtered log.
        if include_all_activities:
            all_activities = eventlog.unique_activities()
            filtered_log_activities = filtered_log.unique_activities()
            for activity in all_activities:
                if activity not in filtered_log_activities:
                    for trace in eventlog.traces:
                        if activity in [event.activity for event in trace.events]:
                            filtered_log.traces.append(trace)
                            break
        
        return filtered_log
