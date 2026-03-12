SHELL := bash
.ONESHELL:
.SHELLFLAGS := -eu -o pipefail -c

.DEFAULT_GOAL := help

help: ## Affiche l'aide
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

run: ## Lance le projet
	uv run flask run

install-dev: ## Installe les deps de dev
	uv sync --group dev

clean: ## Nettoie le projet
	rm -rf .venv .ruff_cache