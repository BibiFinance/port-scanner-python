set dotenv-load := true

help:
    just --list

run:
    uv run flask run

install-dev:
    uv sync --group dev