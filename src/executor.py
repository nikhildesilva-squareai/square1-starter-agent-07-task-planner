"""Plan executor that runs tasks respecting DAG dependencies."""

from src.dag import DAG, Task


class PlanExecutor:
    """Executes tasks from a DAG in dependency-respecting order.

    Handles task failures gracefully — a failed task does not crash
    the entire plan but prevents dependent tasks from executing.
    """

    def __init__(self, model: str = "claude-sonnet-4-20250514"):
        """Initialise the executor.

        Args:
            model: The LLM model to use for task execution.
        """
        self.model = model
        self.results: list[dict] = []

    def execute_plan(self, dag: DAG) -> list[dict]:
        """Execute all tasks in the DAG in valid dependency order.

        Iterates through ready tasks, executes them, and marks them
        complete or failed. Continues until no more tasks can run.

        Args:
            dag: The DAG containing tasks to execute.

        Returns:
            A list of result dicts with keys 'task_id', 'status', and 'output'.
        """
        raise NotImplementedError("TODO: implement execute_plan — iterate ready tasks, execute, handle failures")

    def _execute_task(self, task: Task) -> str:
        """Execute a single task using the LLM.

        Args:
            task: The Task to execute.

        Returns:
            The task output as a string.
        """
        raise NotImplementedError("TODO: implement _execute_task — call LLM to perform the task")
