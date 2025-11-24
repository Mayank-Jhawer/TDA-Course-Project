import os
from dotenv import load_dotenv
from task_planner import TaskPlanner

def main():
    load_dotenv()
    if not os.getenv("GROQ_API_KEY"):
        print("Error: GROQ_API_KEY not set")
        return
    
    print("Task Planning System")
    print("===================")
    
    planner = TaskPlanner("llama-3.1-8b-instant")
    
    tasks = [
        "Create a marketing plan for a new eco-friendly product",
        "Develop a customer feedback analysis system",
        "Plan a software development project with agile methodology"
    ]
    
    print("Available Tasks:")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")
    
    try:
        choice = input(f"\nSelect task (1-{len(tasks)}) or 0 for custom: ")
        if choice == "0":
            task = input("Custom task: ")
            context = input("Context (optional): ")
        else:
            task_index = int(choice) - 1
            task = tasks[task_index]
            context = input("Context (optional): ")
    except:
        task = tasks[0]
        context = ""
    
    print(f"\nStarting: {task}")
    
    result = planner.create_plan(task, context)
    
    print("\n" + "="*40)
    print("Planning Summary")
    print("="*40)
    
    if result["success"]:
        print("✅ Success!")
        print("\nFinal Plan:")
        print("-" * 20)
        final_plan = result["final_plan"]
        for i, step in enumerate(final_plan, 1):
            print(f"{i}. {step}")
        print("-" * 20)
    else:
        print(f"❌ Failed: {result['error']}")

if __name__ == "__main__":
    main()