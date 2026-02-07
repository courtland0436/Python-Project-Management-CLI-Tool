import argparse
import os
import json
from lib.models.user import User
from lib.models.project import Project
from lib.models.task import Task

# ---- USER FUNCTIONS ----
def add_user(args):
    existing = User.find_by_name(args.name)
    if existing:
        print(f"⚠ User '{args.name}' already exists.")
        return
    user = User(name=args.name, email=args.email)
    user.save()
    print(f"✅ User '{user.name}' created successfully!")


def list_users(args):
    users = User.all()
    if not users:
        print("No users found.")
        return
    print("\n👥 Users:")
    for user in users:
        print(user)


# ---- PROJECT FUNCTIONS ----
def add_project(args):
    user = User.find_by_name(args.user)
    if not user:
        print(f"❌ User '{args.user}' not found.")
        return
    existing = Project.find_by_title(args.title)
    if existing:
        print(f"⚠ Project '{args.title}' already exists.")
        return
    project = Project(title=args.title, description=args.description, due_date=args.due)
    project.add_contributor(user.id)
    project.save()
    user.add_project(project.id)
    user.save()
    print(f"✅ Project '{project.title}' added to user '{user.name}'.")


def list_projects(args):
    user = User.find_by_name(args.user)
    if not user:
        print(f"❌ User '{args.user}' not found.")
        return
    if not user.projects:
        print(f"User '{user.name}' has no projects.")
        return
    print(f"\n📂 Projects for {user.name}:")
    all_projects = Project.all()
    for proj in all_projects:
        if proj.id in user.projects:
            print(proj)


# ---- TASK FUNCTIONS ----
def add_task(args):
    project = Project.find_by_title(args.project)
    if not project:
        print(f"❌ Project '{args.project}' not found.")
        return
    task = Task(title=args.title)
    if args.assigned_to:
        assigned_names = [name.strip() for name in args.assigned_to.split(",")]
        for name in assigned_names:
            user = User.find_by_name(name)
            if user:
                task.assign_user(user.id)
            else:
                print(f"⚠ User '{name}' not found. Skipping assignment.")
    task.save()
    project.add_task(task.id)
    project.save()
    print(f"✅ Task '{task.title}' added to project '{project.title}'.")


def list_tasks(args):
    project = Project.find_by_title(args.project)
    if not project:
        print(f"❌ Project '{args.project}' not found.")
        return
    if not project.tasks:
        print(f"No tasks found for project '{project.title}'.")
        return
    all_tasks = Task.all()
    print(f"\n📝 Tasks for project '{project.title}':")
    for t in all_tasks:
        if t.id in project.tasks:
            assigned_names = []
            for user_id in t.assigned_to:
                user = next((u for u in User.all() if u.id == user_id), None)
                if user:
                    assigned_names.append(user.name)
            assigned_str = ", ".join(assigned_names) if assigned_names else "None"
            status_symbol = "✅" if t.status == "completed" else "❌"
            print(f"{t.title} | Status: {t.status} {status_symbol} | Assigned to: {assigned_str}")


def complete_task(args):
    task = Task.find_by_title(args.task)
    if not task:
        print(f"❌ Task '{args.task}' not found.")
        return
    task.mark_complete()
    task.save()
    print(f"✅ Task '{task.title}' marked as completed.")


# ---- CLEAR / RESET DATA ----
def clear_data(args):
    confirm = input("⚠ Are you sure you want to clear ALL data? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("Operation cancelled.")
        return

    files = ["data/users.json", "data/projects.json", "data/tasks.json"]
    for file in files:
        if os.path.exists(file):
            with open(file, "w") as f:
                json.dump([], f)
    print("✅ All data cleared!")


# ---- INTERACTIVE MODE ----
def interactive_mode():
    print("Welcome to the Python Project Management CLI!\n")
    
    while True:
        print("\nSelect an option:")
        print("1. Add User")
        print("2. List Users")
        print("3. Add Project")
        print("4. List Projects")
        print("5. Add Task")
        print("6. List Tasks")
        print("7. Complete Task")
        print("8. Clear All Data")
        print("0. Exit")
        
        choice = input("\nEnter a number: ").strip()
        
        if choice == "1":
            name = input("User Name: ")
            email = input("User Email: ")
            add_user(argparse.Namespace(name=name, email=email))
        elif choice == "2":
            list_users(argparse.Namespace())
        elif choice == "3":
            user_name = input("Assign to User: ")
            title = input("Project Title: ")
            description = input("Description (optional): ")
            due = input("Due Date (YYYY-MM-DD, optional): ")
            add_project(argparse.Namespace(user=user_name, title=title, description=description, due=due))
        elif choice == "4":
            user_name = input("List projects for user: ")
            list_projects(argparse.Namespace(user=user_name))
        elif choice == "5":
            project_title = input("Project: ")
            task_title = input("Task Title: ")
            assigned_to = input("Assign to (comma-separated users, optional): ")
            add_task(argparse.Namespace(project=project_title, title=task_title, assigned_to=assigned_to))
        elif choice == "6":
            project_title = input("Project: ")
            list_tasks(argparse.Namespace(project=project_title))
        elif choice == "7":
            task_title = input("Task to complete: ")
            complete_task(argparse.Namespace(task=task_title))
        elif choice == "8":
            clear_data(argparse.Namespace())
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("❌ Invalid option. Try again.")


# ---- MAIN CLI ----
def main():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    subparsers = parser.add_subparsers(title="Commands", dest="command")

    # User commands
    add_user_parser = subparsers.add_parser("add-user", help="Create a new user")
    add_user_parser.add_argument("--name", required=True, help="User's name")
    add_user_parser.add_argument("--email", required=True, help="User's email")
    add_user_parser.set_defaults(func=add_user)

    list_users_parser = subparsers.add_parser("list-users", help="List all users")
    list_users_parser.set_defaults(func=list_users)

    # Project commands
    add_project_parser = subparsers.add_parser("add-project", help="Create a new project for a user")
    add_project_parser.add_argument("--user", required=True, help="User's name")
    add_project_parser.add_argument("--title", required=True, help="Project title")
    add_project_parser.add_argument("--description", default="", help="Project description")
    add_project_parser.add_argument("--due", default=None, help="Due date (YYYY-MM-DD)")
    add_project_parser.set_defaults(func=add_project)

    list_projects_parser = subparsers.add_parser("list-projects", help="List all projects for a user")
    list_projects_parser.add_argument("--user", required=True, help="User's name")
    list_projects_parser.set_defaults(func=list_projects)

    # Task commands
    add_task_parser = subparsers.add_parser("add-task", help="Add a new task to a project")
    add_task_parser.add_argument("--project", required=True, help="Project title")
    add_task_parser.add_argument("--title", required=True, help="Task title")
    add_task_parser.add_argument("--assigned-to", help="Comma-separated user names to assign")
    add_task_parser.set_defaults(func=add_task)

    list_tasks_parser = subparsers.add_parser("list-tasks", help="List tasks for a project")
    list_tasks_parser.add_argument("--project", required=True, help="Project title")
    list_tasks_parser.set_defaults(func=list_tasks)

    complete_task_parser = subparsers.add_parser("complete-task", help="Mark a task as completed")
    complete_task_parser.add_argument("--task", required=True, help="Task title")
    complete_task_parser.set_defaults(func=complete_task)

    # Clear data command
    clear_parser = subparsers.add_parser("clear-data", help="Clear all JSON data")
    clear_parser.set_defaults(func=clear_data)

    # Interactive mode
    interactive_parser = subparsers.add_parser("start", help="Start interactive CLI mode")
    interactive_parser.set_defaults(func=lambda args: interactive_mode())

    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
