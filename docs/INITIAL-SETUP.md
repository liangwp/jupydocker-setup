# Initial Setup

This document describes the original technical setup of the repo for future
reference.

Note that the exact commands of the tools may change over time, and the repo
itself may be updated over time.

1. Set up `uv` as python environment manager for this project:
    ```
    uv init
    ```
1. Create `src` directory and put main.py inside.
1. Pin python version for use in this project (v3.14 at the time of writing):
    ```
    uv python pin
    ```
1. Set up `.gitignore` using gitignore templates on github.
1. Create placeholder files:
    * `Dockerfile`
    * `docker-compose.yml`
    * `docker-compose.override.yml`
    * `.env`
    * `.env.example`
    * `README.md`
1. Install some initial dependencies:
    ```
    uv add jupyter pandas
    ```
1. Set up initial Dockerfile. [Reference](https://docs.astral.sh/uv/guides/integration/docker/)
1. Add `ruff` to dev dependencies.
    ```
    uv add --dev ruff
    ```
1. Update `uv run` command in Dockerfile with `--no-dev` option.
1. Set up poe the poet as task runner. [Guide](https://pydevtools.com/handbook/how-to/how-to-use-poe-the-poet-as-a-task-runner-with-uv/)
    ```
    uv add --dev poethepoet
    ```
1. Add the following into `pyproject.toml`:
    ```
    [tool.poe.tasks]
    # test = "pytest tests/"
    lint = "ruff check ."
    format = "ruff format ."
    build = "docker compose build"
    up = "docker compose up"
    down = "docker compose down"
    start = ["lint", "format", "build", "up"]
    stop = ["down"]
    ```
