"""Command line interface: lesson measure | reproduce | check."""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys

from .measure import measure_csv
from .verify import pytest_verifier


def _fmt(policy: str, m: dict) -> str:
    return (f"{policy:<16} {m['success']:>6.2f} {m['attempts']:>9.2f} "
            f"{m['retained']:>9.2f} {m['exposed']:>8.2f}")


def cmd_measure(args) -> int:
    header = f"{'policy':<16} {'success':>6} {'attempts':>9} {'retained':>9} {'exposed':>8}"
    for path in args.files:
        print(f"\n{os.path.basename(path)}")
        print(header)
        print("-" * len(header))
        for policy, m in measure_csv(path).items():
            print(_fmt(policy, m))
    return 0


def cmd_check(args) -> int:
    """Confirm a task is well formed: the solution passes, the buggy file fails."""
    task_dir = args.task_dir
    verify = pytest_verifier(task_dir)
    sol = os.path.join(task_dir, "solution.py")
    bug = os.path.join(task_dir, "buggy.py")
    if not os.path.exists(sol):
        print(f"no solution.py in {task_dir}", file=sys.stderr)
        return 2
    ok_solution = verify(open(sol, encoding="utf-8").read())
    ok_buggy = verify(open(bug, encoding="utf-8").read()) if os.path.exists(bug) else False
    print(f"solution passes : {ok_solution}")
    print(f"buggy fails     : {not ok_buggy}")
    return 0 if (ok_solution and not ok_buggy) else 1


def cmd_reproduce(args) -> int:
    """Recompute the headline numbers from the bundled result files."""
    here = os.path.dirname(os.path.abspath(__file__))
    data = os.path.join(os.path.dirname(here), "data", "results")
    files = sorted(glob.glob(os.path.join(data, "*.csv")))
    if not files:
        print("no result files found", file=sys.stderr)
        return 2
    print("Recomputing from bundled results\n" + "=" * 60)
    for path in files:
        summary = measure_csv(path)
        name = os.path.basename(path).replace(".csv", "")
        print(f"\n{name}")
        for policy, m in summary.items():
            print("  " + _fmt(policy, m))
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        prog="lesson",
        description="Verified lesson memory: store the cause, not the code.")
    sub = p.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("measure", help="summarise one or more result files")
    m.add_argument("files", nargs="+")
    m.set_defaults(func=cmd_measure)

    c = sub.add_parser("check", help="verify a task: solution passes, buggy fails")
    c.add_argument("task_dir")
    c.set_defaults(func=cmd_check)

    r = sub.add_parser("reproduce", help="recompute the paper's headline numbers")
    r.set_defaults(func=cmd_reproduce)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
