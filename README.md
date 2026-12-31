# Code Solutions From Class

I use this repo as a small shelf for code I write while explaining math problems in class. Each script is meant to be read next to the problem statement, then run locally.

Most files follow this naming pattern:

- `s1p1.py` means session 1, problem 1.
- `func.py` is a short Python function example.

## Run A Script

Use Python 3. Install the packages once:

```bash
pip install -r requirements.txt
```

Run any problem file from the repo root:

```bash
python s1p1.py
```

Some scripts print symbolic answers with SymPy. A few scripts draw plots with NumPy and Matplotlib.

## Extra Examples

- [Clinic project](clinic_project.py) is a cleaned class project for patient records and appointments.
- [OpenFDA drug lookup](openfda_drug_lookup.py) is a cleaned API parsing example from the chat export.

## Sessions

### Session 1: High School Math Review

- [Problem 1](s1p1.py)
- [Problem 2](s1p2.py)
- [Problem 3](s1p3.py)
- [Problem 4](s1p4.py)
- [Problem 5](s1p5.py)
- [Bonus: equal sums of powers](notes/s1p-bonus.md)

### Session 2: Functions, Part 1

- [Problem 1](s2p1.py)
- [Problem 2](s2p2.py)
- [Problem 3](s2p3.py)
- [Problem 4](s2p4.py)
- [Problem 5](s2p5.py)
- [Problem 6](s2p6.py)
- [Problems 7 and 8](s2p7-8.py), with [proofs](notes/s2p7-8.md)
- [Problem 9](s2p9.py)
- [Problem 10](s2p10.py)
- [Problem 11](s2p11.py)
- [Bonus: additivity on natural numbers](notes/s2p-scoring.md)

### Session 3: Functions, Part 2

- [Problem 1](s3p1.py)
- [Problem 2](s3p2.py), with a [proof](notes/s3p2.md)
- [Bonus: additivity and multiplication](notes/s3p-scoring.md)

### Session 4: Limits And Continuity, Part 1

- [Problem 1](s4p1.py)
- [Problem 2](s4p2.py)
- [Problem 3](s4p3.py)
- [Problem 4](s4p4.py)
- [Problem 5](s4p5.py)
- [Problem 6](s4p6.py)
- [Problem 7](s4p7.py)
- [Problem 8](s4p8.py)
- [Problem 9](s4p9.py)
- [Problem 10](s4p10.py)
- [Bonus: the affine identity](notes/s4p-bonus.md)

### Session 6: Limits And Continuity, Part 2

- [Traffic rate bonus](s6p-bonus.py), with the [worked answer](notes/s6p-bonus.md)

The [bonus index](docs/scoring-placeholders.md) links the original questions to their worked answers.

## Extra Notes

- `docs/problem-index.md` shows how to list the Python files.
- `notes` has one short note for each script.
- `docs/running-scripts.md` explains how I run examples.
- `docs/review-check.md` is the check I use before committing code examples.
- `scripts/compile_problem_files.py` compiles the root Python files.
- `tests` checks file names, requirements, Python syntax, and selected worked answers.

Run the tests from the repo root with `python -m unittest discover -s tests`.


