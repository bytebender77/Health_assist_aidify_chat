#!/bin/bash

# Run the Health Assistant Flask app

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Run the Flask app
python src/main.py

