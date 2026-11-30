.PHONY: help setup clean demo test

PYTHON := python3

help:
	@echo "Quantum Computing Mastery - Build Commands"
	@echo ""
	@echo "Available targets:"
	@echo "  setup  - Install Python dependencies"
	@echo "  demo   - Run demonstration programs"
	@echo "  clean  - Remove generated files"
	@echo "  test   - Run the test suite"

setup:
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -r requirements.txt pytest

demo:
	@echo "Running quantum computing demos..."
	$(PYTHON) run_demos.py

clean:
	@echo "Cleaning generated files..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	rm -rf outputs/ results/ logs/ circuit_diagrams/

test:
	$(PYTHON) -m pytest -q tests
