# default target to run if none is passed in
.DEFAULT_GOAL := help

PROJECT := Agribusiness

# Configurable tools (can be overridden from the command line).
PYTHON ?= python

.PHONY: help install dev seed clean


# ============================================================================
# Help
# ============================================================================

help: ## Show this help message
	@awk 'BEGIN { \
			FS = ":.*##"; \
			printf "%s\n", "$(PROJECT)"; \
			printf "\nUsage:\n  make \033[36m<target>\033[0m\n\n"; \
		} \
		/^##@/ { \
			line = $$0; \
			sub(/^##@[ \t]*/, "", line); \
			printf "\n\033[1m%s\033[0m\n", line; \
			next; \
		} \
		/^[a-zA-Z0-9_.-]+:.*##/ { \
			target = $$1; \
			desc = $$2; \
			gsub(/^[ \t]+|[ \t]+$$/, "", desc); \
			printf "  \033[36m%-16s\033[0m %s\n", target, desc; \
		}' $(MAKEFILE_LIST)


# ============================================================================
##@ Setup
# ============================================================================

install: ## Install project dependencies from requirements.txt
	$(PYTHON) -m pip install -r requirements.txt


# ============================================================================
##@ Development
# ============================================================================

dev: ## Start the Flask development server
	$(PYTHON) app.py

seed: ## Load demo users, listings and purchase requests
	$(PYTHON) scripts/seed.py

clean: ## Remove Python bytecode and cache directories
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
