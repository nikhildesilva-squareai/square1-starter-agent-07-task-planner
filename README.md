# Autonomous Task Planner — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · LLM Agent Architect · Project 7.**

🤖 **Agent project.** This repo provides the project scaffold, function stubs, and contract tests. Read the full brief on Square 1 for guidance.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# P7: Autonomous Task Planner

Build an autonomous task planner that decomposes high-level goals into a dependency-aware DAG of tasks, then executes them in valid order with failure handling.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # Add your ANTHROPIC_API_KEY
```

## Usage

```bash
python -m src.cli --goal "Set up a CI/CD pipeline for a Python project"
```

## Running Tests

```bash
pytest tests/ -v
```

## Project Structure

```
src/
  planner.py   - TaskPlanner: decomposes goals into tasks via LLM
  dag.py       - DAG: dependency graph with topological execution order
  executor.py  - PlanExecutor: runs tasks respecting dependencies
  cli.py       - Command-line interface
tests/
  test_planner.py - Contract tests
```
