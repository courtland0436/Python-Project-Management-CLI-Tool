//PYTHON PROJECT MANAGEMENT CLI TOOL

This Python project implements a simple command-line project management tool for managing users, projects, and tasks.
It uses object-oriented design with User, Project, and Task classes and stores all data locally in JSON files.
The main feature is an interactive CLI mode (python main.py start) that allows users to perform all actions through a menu, making it easy to add users, create projects, assign tasks, mark tasks as completed, and view all data.
Standard CLI commands are also available for direct testing or automation.



//GETTING STARTED
Requirements
• Python 3.8+
• No additional packages required (all dependencies are standard library)



//USAGE
There are two ways to run this tool - INTERACTIVE MODE and STANDARD CLI COMMANDS.

1. INTERACTIVE MODE (Recommended)
Run the app in interactive mode:
```
python main.py start
```
You will see this menu in your command-line:
```
Welcome to the Python Project Management CLI!

Select an option:
1. Add User
2. List Users
3. Add Project
4. List Projects
5. Add Task
6. List Tasks
7. Complete Task
8. Clear All Data
0. Exit
```
Type the number of the action you want to perform and follow the prompts.

Example workflow:
1. Add a user
2. Add a project for that user
3. Add tasks to the project
4. List users, projects, or tasks
5. Complete tasks

All changes are saved automatically in data/ as JSON.


2. STANDARD CLI COMMANDS
Run commands directly without the "interactive mode" menu
```
python main.py add-user --name "Alex" --email "alex@email.com"
python main.py add-project --user "Alex" --title "CLI Tool"
python main.py add-task --project "CLI Tool" --title "Build models" --assigned-to "Alex"
python main.py list-users
python main.py list-projects --user "Alex"
python main.py list-tasks --project "CLI Tool"
python main.py complete-task --task "Build models"
python main.py clear-data   # reset all JSON files
```



//DATA STORAGE
• Users: data/users.json
• Projects: data/projects.json
• Tasks: data/tasks.json
The system uses IDs to link users → projects → tasks for clean and normalized JSON storage.



//NOTES
• Interactive mode (python main.py start) is recommended for ease of use.
• All commands in interactive mode mirror the standard CLI commands.
• Clearing data will permanently remove all users, projects, and tasks.


# Python-Project-Management-CLI-Tool
