"""How much slower does one process get when more processes run at the same time?

Runs the same fixed piece of Python work (similar to GTM: pure Python plus dictionaries and lists) in N processes
at once, for several N, and reports how long one process takes compared with running alone. If 24 processes take
about as long each as 12, the machine has 24 full CPUs for us and run_bo.py can run 8 trials at a time
(--parallel-trials 8). If they take clearly longer, the extra vCPUs are shared and 4 trials at a time is right.

Stop run_bo.py first (it resumes where it stopped), or the measurement is disturbed by it.

Usage:  python tests/bayesian_optimization/bench_cores.py
        python tests/bayesian_optimization/bench_cores.py --counts 1 6 12 18 24
"""
import argparse
import multiprocessing as mp
import time


def work(_):
    t0 = time.perf_counter()
    d, total = {}, 0
    for i in range(30_000_000):
        k = i % 5003
        d[k] = d.get(k, 0) + (i & 7)
        total += len(str(k))
    return time.perf_counter() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--counts", type=int, nargs="+", default=[1, 12, 18, 24])
    args = ap.parse_args()
    ctx = mp.get_context("spawn")
    base = None
    print(f"{'processes':>9}  {'seconds per process':>20}  {'speed per process':>18}  {'total throughput':>17}")
    for n in args.counts:
        with ctx.Pool(n) as pool:
            times = pool.map(work, range(n))
        t = sum(times) / len(times)
        base = base or t
        print(f"{n:9d}  {t:20.2f}  {base / t:17.0%}  {n * base / t:16.1f}x")


if __name__ == "__main__":
    main()
