#!/bin/bash

# Run with environment variable named ASOF_DATE in format YYYY-MM-DD if needed
# Example: ASOF_DATE=2023-10-01 source ./run.sh

# Set environment variable for directory
export DIR=Start\ Your\ Own

# Run the trading script
.venv/bin/python3 trading_script.py