"""Task planner that decomposes high-level goals into executable tasks."""

from src.dag import DAG, Task


class TaskPlanner:
    """Uses an LLM to decompose a high-level goal into a dependency-aware task plan.

    The planner generates a DAG of tasks with appropriate dependencies,
    ensuring each task is concrete and actionable.
    """

    def __init__(self, model: str = "claude-sonnet-4-20250514"):
        """Initialise the planner.

        Args:
            model: The LLM model to use for plan generation.
        """
        self.model = model

    def create_plan(self, goal: str) -> DAG:
        """Decompose a high-level goal into a DAG of tasks.

        Uses an LLM to break the goal into concrete, actionable tasks
        with explicit dependency relationships.

        Args:
            goal: A high-level goal description (e.g. "Deploy a web app").

        Returns:
            A DAG populated with tasks and their dependencies.
        """
        raise NotImplementedError("TODO: implement create_plan — call LLM to decompose goal into tasks with dependencies")
