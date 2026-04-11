name: QA
Pipeline

on:
push:
branches: [master, main]
workflow_dispatch:

jobs:
test:
runs - on: ubuntu - latest

steps:

env:
GEMINI_API_KEY: ${{secrets.GEMINI_API_KEY}}
MISTRAL_API_KEY: ${{secrets.MISTRAL_API_KEY}}

- uses: actions / checkout @ v4

- name: Setup
Python
uses: actions / setup - python @ v5
with:
    python - version: '3.12'

- name: Install
dependencies
run: |
pip
install
pytest
pylint
flake8

- name: Run
linters
run: |
pylint
gemini / --exit - zero | | true
flake8
gemini / --max - line - length = 120 | | true

- name: Generate
test
cases
run: python - m
pipeline.test_generator | | true