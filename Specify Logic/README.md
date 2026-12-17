# Task 01: Specify Logic (VLSI Design Internship)

Simulated practice project. All data is synthetic.

## Specification
`output = (NOT reset) AND enable AND input_a AND input_b`

| reset | enable | input_a | input_b | output |
|---|---|---|---|---|
| 1 | X | X | X | 0 |
| 0 | 0 | X | X | 0 |
| 0 | 1 | 0 | X | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |

X = don't care. The full 16-row table is in `output/truth_table.csv`.

## Clock and reset assumptions
The supplied data has no clock field and does not define timing. These are my assumptions.

- The specified logic is **combinational**: no clock, no stored state. Output depends only on current inputs.
- `reset` is **active high** and overrides `enable` and both inputs.
- `enable` is active high. When it is 0, output is 0 (the previous value is not held).
- If the output is registered in a later task: rising-edge clock, synchronous active-high reset, inputs stable for setup and hold times. This is a proposal and has not been tested.

## Input constraints
- `reset`, `enable`, `input_a`, `input_b` must each be 0 or 1. They are unitless logic levels.
- Missing or non-binary values are rejected, never replaced with a default.
- `case_id` is a text identifier.

## Workflow
1. `input/practice-data.csv` (original: 16 records, 6 fields).
2. Derive the Boolean expression: output is 1 only in case T08.
3. `scripts/validate.py` applies the expression to every row.
4. Results: `output/truth_table.csv`, `validation/validation.csv`, `validation/test_log.txt`.

## Tools and reproduction
Python 3, standard library only. From this folder run:

    python3 scripts/validate.py

## Changes to the input
No values changed. The output table adds `observed_output` and `pass_fail`. The input CSV was retyped from a screenshot of the supplied file.

## Limitations
- Validation uses a Python reference model, not HDL simulation or hardware.
- No timing, clock, metastability or unknown (X/Z) behaviour is verified.
- The missing and non-binary checks are input checks in the script; a physical circuit cannot reject inputs.
