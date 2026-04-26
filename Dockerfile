# Python has introduced breaking changes at minor versions.
# So pin up to minor version.
FROM python:3.14-slim-trixie
COPY --from=ghcr.io/astral-sh/uv:0.11.7 /uv /uvx /bin/

ENV PYTHONUNBUFFERED=1

ARG DEBIAN_FRONTEND=noninteractive

# Set up to use a mounted uv cache. This speeds up docker build time.
ARG UV_LINK_MODE=copy

# Install OS level dependencies
RUN apt-get --yes update \
    && apt-get --yes --no-install-recommends install dumb-init \
    && rm -rf /var/lib/apt/lists/*

# Copy dependencies into app directory, separately from source code.
WORKDIR /var/lib/app
COPY ./pyproject.toml ./uv.lock /var/lib/app/

# Sync the project into a new environment using a mounted cache, and assert the
# lockfile is up to date.
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-dev

# Copy application source code
COPY ./src /var/lib/app/src
# COPY ./migrations /var/lib/app/migrations

# Create non-priviledged user and group.
# Home directory created is /home/appuser
RUN groupadd --gid 3142 appgroup && \
    useradd --create-home --uid 3142 --gid 3142 appuser

# Switch to non-priviledged user.
USER appuser

ENTRYPOINT [ "dumb-init", "--" ]

# uv run tries to install dev deps, and also cache installed stuff to disk.
# This will fail because we installed the app with root but we run with appuser.
# This is also completely unnecessary because the whole intent is to run with a
# static container with fixed dependencies.

CMD [ "uv", "run", "--no-cache", "--no-dev", "./src/main.py" ]
# uv run --no-cache --no-dev jupyter notebook --notebook-dir /home/appuser
