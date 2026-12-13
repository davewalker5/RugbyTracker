#!/usr/bin/env bash

export PROJECT_ROOT=$( cd "$(dirname "$0")/.." ; pwd -P )
cd "$PROJECT_ROOT"

. venv/bin/activate

pip install -e '.[dev]'

export PYTHONPATH="$PROJECT_ROOT/src"
python -m pytest tests