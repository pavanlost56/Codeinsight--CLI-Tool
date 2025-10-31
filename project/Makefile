.PHONY: help install install-dev test lint format clean build release verify test-install setup-dev

# Default target
help:
	@echo "CodeInsight CLI - Makefile Commands"
	@echo "=================================="
	@echo ""
	@echo "Development:"
	@echo "  install         - Install package in development mode"
	@echo "  install-dev     - Install development dependencies"
	@echo "  test            - Run test suite with pytest"
	@echo "  lint            - Run code linting"
	@echo "  format          - Format code with black and isort"
	@echo "  setup-dev       - Complete development environment setup"
	@echo ""
	@echo "Build & Release:"
	@echo "  clean           - Clean build artifacts"
	@echo "  build           - Build distribution packages"
	@echo "  release         - Tag version and push to GitHub"
	@echo ""
	@echo "Verification:"
	@echo "  verify          - Run full verification suite"
	@echo "  test-install    - Test global installation"

# Installation
install:
	@echo "Installing CodeInsight CLI in development mode..."
	pip install -e .
	@echo "✅ Installation complete. Try: codeinsight --help"

install-dev:
	pip install -r requirements.txt -r dev-requirements.txt

# Testing
test:
	pytest tests/ -v

test-cov:
	pytest tests/ --cov=core --cov-report=html

# Code quality
lint:
	flake8 cli.py core/ tests/
	mypy cli.py core/

format:
	black cli.py core/ tests/
	isort cli.py core/ tests/

# Cleanup
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf .coverage htmlcov/ .pytest_cache/

# CodeInsight specific commands
update-embeddings:
	python cli.py update react
	python cli.py update vue
	python cli.py update angular

# Build & Release commands
build: clean
	@echo "Building distribution packages..."
	python setup.py sdist bdist_wheel
	@echo "✅ Build completed"

release: test
	@echo "Creating release..."
	git add .
	git commit -m "release: prepare for global deployment"
	git tag v0.1.0
	git push origin main
	git push origin v0.1.0
	@echo "✅ Release v0.1.0 created and pushed"

# Verification commands
verify: test lint
	@echo "Running full verification suite..."
	pip install -e . > /dev/null 2>&1
	codeinsight --help > /dev/null
	codeinsight update --list-frameworks > /dev/null
	@echo "✅ All verifications passed"

test-install:
	@echo "Testing global installation..."
	pip uninstall codeinsight -y > /dev/null 2>&1 || true
	pip install -e .
	codeinsight --help
	codeinsight update --list-frameworks
	@echo "✅ Global installation test completed"

setup-dev:
	@echo "Setting up development environment..."
	pip install -r requirements.txt -r dev-requirements.txt
	pip install -e .
	@echo "✅ Development environment ready"

update-popular:
	python cli.py update react
	python cli.py update vue  
	python cli.py update next
	python cli.py update svelte

list-frameworks:
	python cli.py update --list-frameworks

dry-run-update:
	python cli.py update react --dry-run
	python cli.py update vue --dry-run