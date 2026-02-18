.PHONY: install test

install:
	pip install -r requirements.txt

test:
	pytest tests/ -v --cov=cart --cov-report=term-missing
