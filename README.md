# jupydocker

This is a basic setup for a python project with built-in jupyter notebook.

## Description

WIP

## Prerequisites

1. [Docker](https://www.docker.com/) >= 29.3.1
1. [Linux](https://en.wikipedia.org/wiki/Linux)
    - Developed on [EndeavourOS](https://endeavouros.com/) Kernel >= 6.19.11-arch1-1
1. [uv](https://docs.astral.sh/uv/) >= 0.11.3

## Quick Start

All commands specified herein are intended to be run from the project root.  
All paths are specified relative to the project root directory.

1. Clone this repository.
1. Create `.env`, and update values as necessary. `.env` file should NOT be
   committed to the repo.
    ```
    cp .env.example .env
    ```
1. Create `docker-compose.override.yml` if customisation of the docker setup is
   necessary. `docker-compose.override.yml` shoud NOT be committed to the repo.
    ```
    touch docker-compose.override.yml
    ```
1. Build and run the project locally:
    ```
    docker compose up --build
    ```
1. Stop the project (from another terminal):
    ```
    docker compose down
    ```

## Jupyter Notebooks


## Development Cycle

After getting the project to work with Quick Start, you may set up for further
development.

1. Set up project dependencies locally, including dev dependencies.
    ```
    uv sync
    ```
1. Lint, format, build and run in a single command (poe the poet is used as
   task runner):
    ```
    uv run poe start
    ```
    * Perform code linting
        ```
        uv run poe lint
        ```
    * Perform code formating
        ```
        uv run poe format
        ```
    * Build the docker image locally:
        ```
        uv run poe build
        ```
    * Run the built docker image locally:
        ```
        uv run poe up
        ```
1. Stop the running container (from another terminal):
    ```
    uv run poe stop
    ```

## Additional Details

Refer to the `./docs` directory.

* ./docs/INITIAL-SETUP.md: A record of commands that were run as part of initial
  project setup.
* ./docs/JUPYTER-NOTEBOOKS.md: How to set up the project to use jupyter notebook
  for experimentation. It is possible to change to jupyter lab, but this is not
  necessary for now.
