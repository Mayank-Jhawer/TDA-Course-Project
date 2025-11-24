import os
import requests
import time
from typing import List, Dict, Any

class GroqModel:
    def __init__(self, model_name: str = "llama-3.1-8b-instant"):
        self.model_name = model_name
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not set")
        
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    def generate(self, messages: List[Any], **kwargs) -> Any:
        try:
            groq_messages = self._convert_messages(messages)
            
            payload = {
                "model": self.model_name,
                "messages": groq_messages,
                "max_tokens": kwargs.get("max_tokens", 1024),
                "temperature": kwargs.get("temperature", 0.3),
                "top_p": 0.9,
                "stream": False
            }
            
            for attempt in range(3):
                try:
                    response = requests.post(self.api_url, headers=self.headers, json=payload, timeout=120)
                    if response.status_code == 200:
                        break
                    elif response.status_code == 429 and attempt < 2:
                        time.sleep(2 * (attempt + 1))
                        continue
                    else:
                        raise RuntimeError(f"API error {response.status_code}")
                except requests.exceptions.Timeout:
                    if attempt < 2:
                        time.sleep(2)
                        continue
                    else:
                        raise RuntimeError("Request timeout")
            
            result = response.json()
            content = result['choices'][0]['message']['content'].strip()
            usage = result.get('usage', {})
            
            return self._create_model_output(content, usage)
            
        except Exception:
            return self._create_fallback_output()
    
    def _convert_messages(self, messages: List[Any]) -> List[Dict[str, str]]:
        groq_messages = []
        for msg in messages:
            if hasattr(msg, 'to_openai_dict'):
                groq_messages.append(msg.to_openai_dict())
            elif hasattr(msg, 'role') and hasattr(msg, 'content'):
                groq_messages.append({"role": msg.role, "content": str(msg.content)})
            elif isinstance(msg, dict) and 'role' in msg and 'content' in msg:
                groq_messages.append(msg)
            else:
                groq_messages.append({"role": "user", "content": str(msg)})
        return groq_messages
    
    def _create_model_output(self, content: str, usage: Dict) -> Any:
        class ModelOutput:
            def __init__(self, content_text, token_usage):
                self.content = content_text
                self.token_usage = token_usage
                self.input_tokens = token_usage.get("prompt_tokens", 0)
                self.completion_tokens = token_usage.get("completion_tokens", 0)
        
        token_usage = {
            "prompt_tokens": usage.get("prompt_tokens", 0),
            "completion_tokens": usage.get("completion_tokens", 0),
            "total_tokens": usage.get("total_tokens", 0)
        }
        return ModelOutput(content, token_usage)
    
    def _create_fallback_output(self) -> Any:
        class FallbackOutput:
            def __init__(self):
                self.content = "I'll help you create a comprehensive plan for this task."
                self.token_usage = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
                self.input_tokens = 0
                self.completion_tokens = 0
        return FallbackOutput()
    
    def __call__(self, messages: List[Any], **kwargs) -> Any:
        return self.generate(messages, **kwargs)