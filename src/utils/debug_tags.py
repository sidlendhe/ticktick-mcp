"""
Debug script to see what the task structure looks like
"""
import os
import json
from src.api.ticktick_api import TickTickAPI
from dotenv import load_dotenv

load_dotenv()

def debug_tasks():
    """Check task structure and tags"""

    access_token = os.getenv('TICKTICK_ACCESS_TOKEN')

    if not access_token:
        print("❌ No access token found!")
        return

    api = TickTickAPI(access_token)

    # Get all projects
    projects = api.get_projects()

    if not projects:
        print("❌ Failed to fetch projects.")
        return

    print("Your projects:")
    on_my_mind_id = None
    for project in projects:
        print(f"  - {project['name']} (ID: {project['id']})")
        if 'on my mind' in project['name'].lower() or project['name'] == 'Inbox':
            on_my_mind_id = project['id']

    if not on_my_mind_id:
        print("\nPlease enter the project ID for 'On My Mind':")
        on_my_mind_id = input("Project ID: ").strip()

    print(f"\n📋 Fetching tasks from project {on_my_mind_id}...\n")

    project_data = api.get_projects_data(on_my_mind_id)

    if not project_data:
        print("❌ Failed to fetch project data.")
        return

    tasks = project_data.get('tasks', [])

    print(f"Found {len(tasks)} total tasks\n")

    # Show first few tasks with their structure
    print("="*60)
    print("Sample task structures:")
    print("="*60)

    for i, task in enumerate(tasks[:3]):
        print(f"\n--- Task {i+1} ---")
        print(f"Title: {task.get('title', 'N/A')}")
        print(f"Tags field: {task.get('tags', 'NO TAGS FIELD')}")
        print(f"Tag names field: {task.get('tagNames', 'NO TAG_NAMES FIELD')}")
        print(f"\nAll fields in task:")
        for key in task.keys():
            if key not in ['title', 'content']:
                print(f"  - {key}: {task[key]}")

    # Search for tasks that might have tennis-related data
    print("\n" + "="*60)
    print("Tasks with 'tennis' in any field:")
    print("="*60)

    tennis_tasks = []
    for task in tasks:
        task_str = json.dumps(task).lower()
        if 'tennis' in task_str:
            tennis_tasks.append(task)
            print(f"\n✅ Found: {task.get('title', 'Untitled')}")
            print(f"   Tags: {task.get('tags', [])}")
            print(f"   Tag names: {task.get('tagNames', [])}")

    print(f"\n📊 Summary: Found {len(tennis_tasks)} tasks containing 'tennis'")

if __name__ == "__main__":
    debug_tasks()
