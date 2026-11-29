def build_dashboard(
    project_name: str,
    project_status: str,
    total_tasks: int,
    completed_tasks: int,
) -> dict:
    if not isinstance(project_name, str) or not project_name.strip():
        raise ValueError("Project name is required.")
    if not isinstance(project_status, str) or not project_status.strip():
        raise ValueError("Project status is required.")
    if (
        isinstance(total_tasks, bool)
        or not isinstance(total_tasks, int)
        or isinstance(completed_tasks, bool)
        or not isinstance(completed_tasks, int)
    ):
        raise ValueError("Task counts must be integers.")
    if total_tasks < 0 or completed_tasks < 0 or completed_tasks > total_tasks:
        raise ValueError("Task counts must satisfy 0 <= completed_tasks <= total_tasks.")

    return {
        "project_name": project_name.strip(),
        "project_status": project_status.strip(),
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": total_tasks - completed_tasks,
    }
