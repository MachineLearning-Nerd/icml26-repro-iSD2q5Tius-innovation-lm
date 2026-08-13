# Verification run

~~~bash
python3 -m py_compile repro/src/innovation.py repro/src/verify_innovation.py repro/src/finalize_gate.py
python3 repro/src/verify_innovation.py
python3 repro/src/finalize_gate.py
~~~

Expected output: finite proxies 6/6, paper claims independently verified 0/6,
overall INCONCLUSIVE.
