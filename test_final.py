# test_custom_planning.py
import os
from dotenv import load_dotenv
from task_planner import TaskPlanner

load_dotenv()

def test_custom_planning():
    planner = TaskPlanner()
    
    # Test simple planning task
    task = "Plan a birthday party for 20 people"
    print(f"Testing custom planning for: {task}")
    
    result = planner.create_plan(task)
    
    if result["success"]:
        print("✅ Custom planning test passed!")
        print(f"Final plan has {len(result['final_plan'])} steps")
    else:
        print(f"❌ Planning failed: {result['error']}")

if __name__ == "__main__":
    test_custom_planning()