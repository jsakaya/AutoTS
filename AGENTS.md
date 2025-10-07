# Repository Guidelines

## Project Structure & Module Organization
AutoTS code lives in `autots/`, with domain-focused subpackages: `datasets` supplies sample time series loaders, `models` stores individual model families and ensembles, `evaluator` powers scoring/benchmark utilities, `templates` holds reusable configuration presets, and `tools` exposes helper transforms. Tests mirror this layout inside `tests/`, while rendered examples and API docs sit in `docs/`. Use `production_example.py` for an end-to-end demonstration and `test.py` as the exploratory harness noted in release notes.

## Build, Test, and Development Commands
- `python -m pip install -e .[additional]` installs AutoTS in editable mode with the optional backends required by integration tests.
- `python -m build` produces source and wheel distributions (preferred over `setup.py` invocations).
- `python -m pytest tests` runs the full regression suite; expect long runtimes because some cases fit full ensembles.
- `python -m pytest tests/test_autots.py::AutoTSTest::test_autots` or `python -m unittest discover tests` are faster smoke checks when iterating locally.
- `python production_example.py` executes the lightweight pipeline showcased in the README and is useful for sanity-checking templates.

## Coding Style & Naming Conventions
Match existing Python style: 4-space indentation, lowercase `snake_case` for modules/functions, `PascalCase` for classes, and descriptive constants in `UPPER_SNAKE_CASE`. Format touched files with `black ./autots -l 88 -S` as noted in the maintainer workflow. Prefer docstrings that clarify modeling assumptions, and co-locate helper functions with their calling module (e.g., new transforms in `autots/tools`).

## Testing Guidelines
Add or update unit tests beside the feature under `tests/`. Use unittest-compatible patterns so both `pytest` and `unittest` runners succeed. When optional libraries (Prophet, LightGBM, etc.) are required, guard imports and provide fallbacks to keep CI green. Aim to cover new forecasting paths with deterministic datasets from `autots.datasets`, and document any long-running scenarios in the PR description.

## Commit & Pull Request Guidelines
Keep commits focused with concise subject lines; release history shows preference for version-tagged summaries like `0.6.21`. Reference the affected module (`models`, `evaluator`, etc.) in feature commits and mention breaking changes explicitly. Pull requests should include: a short problem statement, before/after metrics or sample forecasts when behavior changes, notes on optional dependencies, and confirmation that targeted tests passed. Link related issues and attach updated docs or images under `docs/` or `img/` when applicable.
