"""Contract tests for the autonomous task planner."""

import pytest

from src.dag import DAG, Task, TaskStatus
from src.planner import TaskPlanner
from src.executor import PlanExecutor


class TestDAG:
    """Test that the DAG respects task dependencies."""

    def test_dag_respects_dependencies(self):
        """Tasks with unmet dependencies must not appear in get_ready_tasks()."""
        dag = DAG()

        task_a = Task(id="a", description="First task", dependencies=[])
        task_b = Task(id="b", description="Second task", dependencies=["a"])

        dag.add_task(task_a)
        dag.add_task(task_b)

        ready = dag.get_ready_tasks()
        ready_ids = [t.id for t in ready]

        assert "a" in ready_ids, "Task A (no deps) must be ready"
        assert "b" not in ready_ids, "Task B (depends on A) must NOT be ready yet"


class TestTaskPlanner:
    """Test that the planner decomposes goals into tasks."""

    def test_planner_decomposes_goal_into_tasks(self):
        """create_plan() must return a DAG with at least two tasks."""
        planner = TaskPlanner()
        dag = planner.create_plan("Build and deploy a REST API")

        assert isinstance(dag, DAG), "create_plan must return a DAG"
        assert len(dag.tasks) >= 2, "Plan must contain at least 2 tasks"

        for task in dag.tasks.values():
            assert task.description, "Every task must have a description"


class TestPlanExecutor:
    """Test that the executor handles task failure gracefully."""

    def test_executor_handles_task_failure_gracefully(self):
        """execute_plan() must not raise on task failure; failed tasks appear in results."""
        dag = DAG()
        dag.add_task(Task(id="t1", description="A task that may fail", dependencies=[]))

        executor = PlanExecutor()
        results = executor.execute_plan(dag)

        assert isinstance(results, list), "Results must be a list"
        assert len(results) >= 1, "Must have at least one result entry"
        for r in results:
            assert "task_id" in r, "Each result must include task_id"
            assert "status" in r, "Each result must include status"
