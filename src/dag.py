"""Directed acyclic graph for task dependency management."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class TaskStatus(Enum):
    PENDING = "pending"
    READY = "ready"
    RUNNING = "running"
    COMPLETE = "complete"
    FAILED = "failed"


@dataclass
class Task:
    """A single task in the execution plan."""

    id: str
    description: str
    dependencies: list[str] = field(default_factory=list)
    status: TaskStatus = TaskStatus.PENDING
    result: str | None = None


class DAG:
    """A directed acyclic graph that manages task dependencies.

    Tasks can only execute when all their dependencies are complete.
    The DAG validates that no cycles exist and provides tasks in
    valid execution order.
    """

    def __init__(self):
        self.tasks: dict[str, Task] = {}

    def add_task(self, task: Task) -> None:
        """Add a task to the DAG.

        Args:
            task: The Task to add.

        Raises:
            ValueError: If adding this task would create a cycle or
                        if a dependency references a non-existent task.
        """
        raise NotImplementedError("TODO: implement add_task — insert task and validate no cycles exist")

    def get_ready_tasks(self) -> list[Task]:
        """Return all tasks whose dependencies are complete and are pending execution.

        Returns:
            List of Task objects that are ready to execute.
        """
        raise NotImplementedError("TODO: implement get_ready_tasks — find tasks with all dependencies complete")

    def mark_complete(self, task_id: str, result: str = "") -> None:
        """Mark a task as successfully completed.

        Args:
            task_id: The ID of the task to mark complete.
            result: Optional result string from task execution.

        Raises:
            KeyError: If task_id does not exist in the DAG.
        """
        raise NotImplementedError("TODO: implement mark_complete — update task status and result")

    def mark_failed(self, task_id: str, error: str = "") -> None:
        """Mark a task as failed.

        Args:
            task_id: The ID of the task to mark as failed.
            error: Optional error message.

        Raises:
            KeyError: If task_id does not exist in the DAG.
        """
        raise NotImplementedError("TODO: implement mark_failed — update task status to FAILED")
