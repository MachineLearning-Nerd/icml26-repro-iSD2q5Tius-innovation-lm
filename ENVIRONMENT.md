# Environment boundary

## Metadata-only verification

The standardization checks require Python 3's standard library and Git:

~~~bash
python3 -m py_compile repro/src/finalize_gate.py verify_final.py
python3 repro/src/finalize_gate.py
python3 verify_final.py
~~~

These commands do not import the authors' code or execute the scientific
diagnostic runner. They validate committed JSON, documentation, branch
metadata, and commit identities.

## Scientific runner boundary

repro/src/verify_innovation.py is a separate clean-room NumPy diagnostic. Its
committed output is preserved as historical finite evidence, but it was not run
by this documentation/attribution pass. Running it would still test only the
listed special constructions; it would not reproduce the paper's general
probabilistic framework or empirical explorations.

The repository does not claim an environment for n-gram, semantic-innovation,
or human/model-judge experiments because their data, models, and protocols are
absent.
