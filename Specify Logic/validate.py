"""Reference model and tests for Task 01. Run from the project root: python3 scripts/validate.py"""
import csv

FIELDS = ["reset", "enable", "input_a", "input_b"]

def logic(row):
    """output = (NOT reset) AND enable AND input_a AND input_b"""
    v = {}
    for k in FIELDS:
        x = str(row.get(k, "")).strip()
        if x == "":
            return f"REJECT: missing {k}"
        if x not in ("0", "1"):
            return f"REJECT: {k}={x} is not 0/1"
        v[k] = int(x)
    return str((1 - v["reset"]) & v["enable"] & v["input_a"] & v["input_b"])

log = []
def say(s):
    print(s); log.append(s)

# Full truth table
rows = list(csv.DictReader(open("input/practice-data.csv")))
passed = 0
with open("output/truth_table.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["case_id", *FIELDS, "expected_output", "observed_output", "pass_fail"])
    for r in rows:
        obs = logic(r)
        ok = obs == r["expected_output"]
        passed += ok
        res = "PASS" if ok else "FAIL"
        w.writerow([r["case_id"], *[r[k] for k in FIELDS], r["expected_output"], obs, res])
        say(f'{r["case_id"]} {" ".join(k+"="+r[k] for k in FIELDS)} expected={r["expected_output"]} observed={obs} {res}')
combos = {tuple(r[k] for k in FIELDS) for r in rows}
say(f"SWEEP: {passed}/{len(rows)} passed; {len(combos)}/16 unique input combinations")

# Required validation cases (synthetic)
def case(r, e, a, b): return dict(zip(FIELDS, (r, e, a, b)))
tests = [
    ("T01", "Normal input: reset=0 enable=1 a=1 b=1", case("0","1","1","1"), "1"),
    ("T02", "Missing or empty input: input_b empty (synthetic)", case("0","1","1",""), "REJECT: missing input_b"),
    ("T03", "Constraint violation: input_a=2 (synthetic)", case("0","1","2","1"), "REJECT: input_a=2 is not 0/1"),
    ("T04", "Reset priority: reset=1 enable=1 a=1 b=1", case("1","1","1","1"), "0"),
]
with open("validation/validation.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"])
    for tid, name, inp, exp in tests:
        obs = logic(inp); res = "PASS" if obs == exp else "FAIL"
        w.writerow([tid, name, exp, obs, res, f"validation/test_log.txt, line starting 'CHECK {tid}'"])
        say(f"CHECK {tid} input={inp} expected='{exp}' observed='{obs}' {res}")
open("validation/test_log.txt", "w").write("\n".join(log) + "\n")
