#!/usr/bin/env python3
"""Run the repository tests side by side: one process per test file, JOBS at a time. Exit 0 = every test ran and passed.

The same tests as `python3 -m unittest discover -s tests -t .`, which keeps working; the counts are compared.
"""
import os
import re
import subprocess
import sys
import time
import unittest
from concurrent.futures import ThreadPoolExecutor

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JOBS = 6  # about 2 to 3 busy cores: several worktrees may run this at once on one machine
# Longer than all the others together: one process per test class.
SPLIT = ("test_wip_commits",)
# Started before the rest, so that no long file is left to run alone at the end.
FIRST = SPLIT + ("test_gate", "test_wave_preflight")


def cases(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from cases(item)
        else:
            yield item


def discover(pattern):
    """Discovery makes a failed test of a file that cannot be imported, whatever it raises, `SystemExit` too."""
    loader = unittest.TestLoader()
    return loader.discover(os.path.join(REPO, "tests"), pattern, REPO), loader.errors


def parts():
    """(file, the arguments of `python3 -m unittest`, the number of its tests) for every part, and what discovery counts."""
    names = sorted(name[:-3] for name in os.listdir(os.path.join(REPO, "tests")) if re.fullmatch(r"test\w*\.py", name))
    found = []
    for name in sorted(names, key=lambda name: FIRST.index(name) if name in FIRST else len(FIRST)):
        file = f"{name}.py"
        suite, errors = discover(file)
        tests = list(cases(suite))
        if name in SPLIT and not errors:
            classes = [type(test).__name__ for test in tests]
            found += [(file, [f"tests.{name}.{one}"], classes.count(one)) for one in dict.fromkeys(classes)]
        else:
            found.append((file, ["discover", "-s", "tests", "-t", ".", "-p", file], len(tests)))
    return found, discover("test*.py")[0].countTestCases()


def environment():
    """On macOS `/usr/bin/git` looks for the real git at every call, which takes longer than the call itself, and the
    tests make thousands of them. The folder of git's own programs holds that same git; only the variables for compilers
    (`SDKROOT` and the like) that `/usr/bin/git` sets for its children are missing."""
    done = subprocess.run(["git", "--exec-path"], capture_output=True, text=True, check=True)
    return {**os.environ, "PATH": done.stdout.strip() + os.pathsep + os.environ.get("PATH", "")}


def run(part, env):
    """The number of tests that ran, and the output when something is wrong, else None."""
    _file, args, expected = part
    done = subprocess.run([sys.executable, "-m", "unittest", *args], cwd=REPO, env=env, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
    ran = re.findall(r"^Ran (\d+) tests? in ", done.stdout, re.M)
    count = int(ran[-1]) if ran else 0
    if done.returncode == 0 and count == expected:
        return count, None
    return count, f"{done.stdout.rstrip()}\nexit code {done.returncode}, {count} of {expected} tests ran"


def main():
    start = time.monotonic()
    sys.path.insert(0, REPO)
    found, expected = parts()
    env = environment()
    total, failed = 0, []
    with ThreadPoolExecutor(JOBS) as pool:
        for (file, args, _count), (count, wrong) in zip(found, pool.map(lambda part: run(part, env), found)):
            total += count
            if wrong is not None:
                failed.append(f"tests/{file}")
                print(f"FAIL  tests/{file} (python3 -m unittest {' '.join(args)})\n{wrong}\n", flush=True)
    print(f"{total} tests, {time.monotonic() - start:.0f} s")
    if total != expected:
        print(f"FAIL  discovery finds {expected} tests")
    if failed:
        print("failed: " + ", ".join(dict.fromkeys(failed)))
    return 1 if failed or total != expected else 0


if __name__ == "__main__":
    sys.exit(main())
