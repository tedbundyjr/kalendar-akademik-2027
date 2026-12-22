.PHONY: build validate check

build:
	python3 tools/build.py

validate:
	python3 tools/validate.py

check:
	python3 tools/build.py --check
	python3 tools/validate.py
