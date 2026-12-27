.PHONY: check python-check lean-check

check: python-check lean-check

python-check:
	python scripts/check_project.py
	python -m unittest discover -s tests -v

lean-check:
	lake exe cache get
	lake build RFTFermat
	lake env lean RFTFermat/AxiomAudit.lean
