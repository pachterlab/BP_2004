PYTHON ?= python3
.PHONY: check paper example figures
check:
	$(PYTHON) analysis/verify.py
	$(PYTHON) analysis/reproduce.py

paper:
	$(PYTHON) analysis/build_manuscript.py

example:
	$(PYTHON) software/example.py

figures:
	$(PYTHON) analysis/figures.py
