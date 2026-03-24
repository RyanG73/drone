# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Build / Run

- Install dependencies: `uv sync`
- Run a module: `uv run python -m drone.control`

## Testing

- Run all tests: `uv run pytest`
- Run a single test: `uv run pytest tests/test_control.py::test_name -v`

## Lint / Format

- Check: `uv run ruff check src/ tests/`
- Fix: `uv run ruff check --fix src/ tests/`
- Format: `uv run ruff format src/ tests/`

## Architecture

Async-first design using MAVSDK for PX4/ArduPilot communication over MAVLink.

- `src/drone/config.py` — connection params and vehicle configuration
- `src/drone/control.py` — high-level async flight commands (connect, arm, takeoff, land)
- `src/drone/telemetry.py` — async telemetry streams (position, battery, attitude)

## Conventions

- Python 3.12+, src layout (`src/drone/`)
- `uv` for dependency management and running scripts
- Ruff for linting and formatting (line length 99)
- pytest for tests (`tests/` directory)
- All drone I/O is async (MAVSDK is async)
- Default MAVSDK SITL connection: `udp://:14540`
