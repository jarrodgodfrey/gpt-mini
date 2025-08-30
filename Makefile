.PHONY: help install install-dev clean test lint format check build publish

help: ## Show this help message
	@echo "GPT Mini - Learning Playground for GPT Models"
	@echo ""
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install the project and dependencies
	pip install -e .

install-dev: ## Install the project with development dependencies
	pip install -e ".[dev]"

clean: ## Clean up build artifacts and cache
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf __pycache__/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

test: ## Run tests
	pytest

lint: ## Run linting checks
	flake8 gpt_trainer.py experiment.py utils.py demo.py
	mypy gpt_trainer.py experiment.py utils.py demo.py

format: ## Format code with black
	black gpt_trainer.py experiment.py utils.py demo.py

check: format lint test ## Run all checks (format, lint, test)

build: ## Build the package
	python -m build

publish: ## Publish to PyPI (if configured)
	python -m twine upload dist/*

run-demo: ## Run the interactive demo
	python demo.py

run-trainer: ## Run the main GPT trainer
	python gpt_trainer.py

run-experiments: ## Run experiments
	python experiment.py

quick-test: ## Run quick functionality test
	python demo.py --test

setup-repo: ## Initial Git repository setup
	@echo "Setting up Git repository..."
	git init
	git add .
	git commit -m "Initial commit: GPT Mini learning project"
	@echo "Repository initialized! Now you can:"
	@echo "1. Add your remote: git remote add origin <your-repo-url>"
	@echo "2. Push: git push -u origin main"
