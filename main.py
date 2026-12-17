import argparse
from rich.console import Console
from rich.table import Table
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data

console = Console()


def main():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add-user
    p_user = subparsers.add_parser("add-user", help="Add a new user")
    p_user.add_argument("--name", required=True, help="User full name")
    p_user.add_argument("--email", required=True, help="User email address")

    # add-project
    p_proj = subparsers.add_parser("add-project", help="Add a new project")
    p_proj.add_argument("--title", required=True, help="Project title")
    p_proj.add_argument("--description", default="", help="Project description")
    p_proj.add_argument("--due-date", required=True, help="Due date (YYYY-MM-DD)")
    p_proj.add_argument("--owner-id", type=int, required=True, help="Owner User ID")

    # add-task
    p_task = subparsers.add_parser("add-task", help="Add a new task")
    p_task.add_argument("--title", required=True, help="Task title")
    p_task.add_argument("--project-id", type=int, required=True, help="Project ID")
    p_task.add_argument("--assigned-to", type=int, required=True, help="Assignee User ID")

    # list-projects
    subparsers.add_parser("list-projects", help="List all projects and their tasks")

    # complete-task
    p_done = subparsers.add_parser("complete-task", help="Mark a task as completed")
    p_done.add_argument("--task-id", type=int, required=True, help="Task ID")

    args = parser.parse_args()
    users, projects, tasks = load_data()

    try:
        if args.command == "add-user":
            user = User(args.name, args.email)
            users.append(user)
            save_data(users, projects, tasks)
            console.print(f"[green]Added user:[/green] {user} (ID: {user.id})")

        elif args.command == "add-project":
            if not any(u.id == args.owner_id for u in users):
                console.print(f"[red]Error:[/red] User ID {args.owner_id} not found.")
                return
            proj = Project(args.title, args.description, args.due_date, args.owner_id)
            projects.append(proj)
            save_data(users, projects, tasks)
            console.print(f"[green]Added project:[/green] {proj.title} (ID: {proj.id})")

        elif args.command == "add-task":
            if not any(p.id == args.project_id for p in projects):
                console.print(f"[red]Error:[/red] Project ID {args.project_id} not found.")
                return
            if not any(u.id == args.assigned_to for u in users):
                console.print(f"[red]Error:[/red] User ID {args.assigned_to} not found.")
                return
            task = Task(args.title, args.project_id, args.assigned_to)
            tasks.append(task)
            save_data(users, projects, tasks)
            console.print(f"[green]Added task:[/green] {task.title} (ID: {task.id})")

        elif args.command == "list-projects":
            if not projects:
                console.print("[yellow]No projects found.[/yellow]")
                return
            table = Table(title="Projects & Tasks")
            table.add_column("ID", style="cyan")
            table.add_column("Title", style="bold")
            table.add_column("Due Date")
            table.add_column("Tasks")

            for p in projects:
                proj_tasks = [t for t in tasks if t.project_id == p.id]
                task_str = (
                    "\n".join(f"[{t.id}] {t.title} ({t.status})" for t in proj_tasks)
                    if proj_tasks
                    else "No tasks"
                )
                table.add_row(str(p.id), p.title, p.due_date, task_str)
            console.print(table)

        elif args.command == "complete-task":
            task = next((t for t in tasks if t.id == args.task_id), None)
            if not task:
                console.print(f"[red]Error:[/red] Task ID {args.task_id} not found.")
                return
            task.status = "completed"
            save_data(users, projects, tasks)
            console.print(f"[green]Completed task:[/green] {task.title} (ID: {task.id})")

    except ValueError as e:
        console.print(f"[red]Validation Error:[/red] {e}")


if __name__ == "__main__":
    main()