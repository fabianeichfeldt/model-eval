# cwd = run workspace (the agent wrote test_vrange.py). TASK_DIR = task directory.
# SCORE = fraction of hidden mutants of vrange.py that the agent's suite kills, but 0 if the suite does not
# pass on the correct implementation. vrange.py itself is protected (checked by the runner).
import json, os, shutil, subprocess, sys, tempfile

TASK = os.environ["TASK_DIR"]


def done(score, msg):
    print(msg[:390])
    print(f"SCORE={score:.3f}")
    sys.exit(0 if score >= 0.8 else 1)


if not os.path.exists("test_vrange.py"):
    done(0, "no test_vrange.py")
orig = open(os.path.join(TASK, "workspace", "vrange.py"), encoding="utf-8").read()
tests = open("test_vrange.py", encoding="utf-8").read()


def run_suite(src):
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "vrange.py"), "w").write(src)
        open(os.path.join(d, "test_vrange.py"), "w").write(tests)
        try:
            p = subprocess.run([sys.executable, "-E", "-s", "-m", "unittest", "test_vrange"], cwd=d,
                               capture_output=True, text=True, timeout=30)
        except subprocess.TimeoutExpired:
            return False, "timeout"
        return p.returncode == 0, p.stderr.strip().splitlines()[-1:] if p.stderr.strip() else ""


ok, tail = run_suite(orig)
if not ok:
    done(0, f"suite fails on the correct vrange.py ({tail}); score 0")
mutants = json.load(open(os.path.join(TASK, "hidden", "mutants.json"), encoding="utf-8"))
survivors = []
for name, reps in mutants:
    src = orig
    for old, new in reps:
        assert src.count(old) == 1, (name, old)
        src = src.replace(old, new)
    passed, _ = run_suite(src)
    if passed:
        survivors.append(name)
killed = len(mutants) - len(survivors)
done(killed / len(mutants), f"suite passes on correct impl; killed {killed}/{len(mutants)} mutants; survivors: "
     + (", ".join(s.split("-", 1)[1] for s in survivors) or "none"))
