"""Command-line interface for the autonomous task planner."""

import argparse

from src.planner import TaskPlanner
from src.executor import PlanExecutor


def main():
    """Run the task planner from the command line."""
    parser = argparse.ArgumentParser(description="Autonomous Task Planner")
    parser.add_argument("--goal", required=True, help="High-level goal to plan and execute")
    args = parser.parse_args()

    planner = TaskPlanner()
    dag = planner.create_plan(args.goal)

    print(f"Plan created with {len(dag.tasks)} tasks")
    for task in dag.tasks.values():
        deps = ", ".join(task.dependencies) if task.dependencies else "none"
        print(f"  [{task.id}] {task.description} (deps: {deps})")

    executor = PlanExecutor()
    results = executor.execute_plan(dag)

    print("\n=== Execution Results ===")
    for r in results:
        print(f"  [{r['task_id']}] {r['status']}: {r['output'][:100]}")


if __name__ == "__main__":
    main()
