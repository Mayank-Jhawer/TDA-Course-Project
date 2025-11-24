import os
from groq_wrapper import GroqModel
from typing import List, Dict, Any
from datetime import datetime

class TaskPlanner:
    def __init__(self, model_name: str = "llama-3.1-8b-instant"):
        self.model = GroqModel(model_name)
        self.current_plan = None
    
    def create_plan(self, task: str, context: str = "") -> Dict[str, Any]:
        print(f"Creating plan for: {task}")
        
        self.current_plan = {
            "task": task,
            "context": context,
            "status": "draft",
            "created_at": datetime.now().isoformat(),
            "plan_steps": [],
            "modifications": []
        }
        
        try:
            initial_plan = self._generate_initial_plan(task, context)
            self.current_plan["plan_steps"] = initial_plan
            
            print("\nInitial Plan:")
            self._display_plan(initial_plan)
            
            approval_result = self._request_plan_approval(initial_plan, "initial plan")
            
            if approval_result == "approved":
                self.current_plan["status"] = "approved"
                self.current_plan["final_plan"] = initial_plan
                return {"success": True, "final_plan": initial_plan, "plan_details": self.current_plan}
            
            elif approval_result.startswith("modified:"):
                modification = approval_result.replace("modified:", "").strip()
                self.current_plan["modifications"].append(modification)
                
                revised_plan = self._generate_revised_plan(initial_plan, modification, task, context)
                self.current_plan["plan_steps"] = revised_plan
                
                print("\nRevised Plan:")
                self._display_plan(revised_plan)
                
                final_approval = self._request_plan_approval(revised_plan, "revised plan")
                
                if final_approval == "approved":
                    self.current_plan["status"] = "approved"
                    self.current_plan["final_plan"] = revised_plan
                    return {"success": True, "final_plan": revised_plan, "plan_details": self.current_plan}
                else:
                    self.current_plan["status"] = "rejected"
                    return {"success": False, "error": "Plan rejected after modifications", "plan_details": self.current_plan}
            
            else:
                self.current_plan["status"] = "rejected"
                return {"success": False, "error": "Plan rejected", "plan_details": self.current_plan}
            
        except Exception as e:
            self.current_plan["status"] = "failed"
            return {"success": False, "error": str(e), "plan_details": self.current_plan}
    
    def _generate_initial_plan(self, task: str, context: str) -> List[str]:
        prompt = f"Create a step-by-step plan for: {task}\nContext: {context}\nProvide 5-8 clear steps as a numbered list."
        messages = [{"role": "user", "content": prompt}]
        response = self.model.generate(messages, max_tokens=800)
        return self._parse_plan_response(response.content)
    
    def _generate_revised_plan(self, original_plan: List[str], modification: str, task: str, context: str) -> List[str]:
        original_plan_text = "\n".join([f"{i+1}. {step}" for i, step in enumerate(original_plan)])
        prompt = f"Revise this plan:\nTask: {task}\nContext: {context}\nOriginal Plan:\n{original_plan_text}\nModification: {modification}\nProvide revised steps as a numbered list."
        messages = [{"role": "user", "content": prompt}]
        response = self.model.generate(messages, max_tokens=800)
        return self._parse_plan_response(response.content)
    
    def _parse_plan_response(self, response_text: str) -> List[str]:
        steps = []
        lines = response_text.strip().split('\n')
        for line in lines:
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith('-') or line.startswith('*')):
                clean_step = line.split('.', 1)[-1] if '.' in line and line[0].isdigit() else line[1:] if line[0] in ['-', '*'] else line
                clean_step = clean_step.strip()
                if clean_step:
                    steps.append(clean_step)
        
        if not steps:
            import re
            sentences = re.split(r'[.!?]+', response_text)
            steps = [s.strip() for s in sentences if s.strip() and len(s.strip()) > 10]
        
        return steps[:10]
    
    def _request_plan_approval(self, plan_steps: List[str], plan_type: str) -> str:
        print(f"\n{plan_type.title()} Approval Requested:")
        self._display_plan(plan_steps)
        
        while True:
            response = input("\nApprove? (y/n/modify): ").lower().strip()
            if response in ['y', 'yes']:
                return "approved"
            elif response in ['n', 'no']:
                return "rejected"
            elif response in ['m', 'modify']:
                modification = input("Modification: ")
                return f"modified: {modification}"
            else:
                print("Enter y, n, or modify")
    
    def _display_plan(self, plan_steps: List[str]):
        for i, step in enumerate(plan_steps, 1):
            print(f"  {i}. {step}")