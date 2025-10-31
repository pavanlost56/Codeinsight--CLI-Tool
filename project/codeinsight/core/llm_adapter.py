"""
LLM Adapter for Ollama/LM Studio with streaming support.
Handles local model API communication with async streaming.
"""

import asyncio
import json
from typing import AsyncGenerator, Dict, Any, Optional, List
import aiohttp
import requests
from rich.console import Console


class LLMAdapter:
    """Async adapter for local LLM inference (Ollama/LM Studio)."""
    
    def __init__(
        self,
        base_url: str = "http://localhost:11434",
        default_model: str = "llama3:8b",
        console: Optional[Console] = None
    ):
        self.base_url = base_url.rstrip("/")
        self.current_model = default_model
        self.console = console or Console()
        self.conversation_history: List[Dict[str, str]] = []
        
    def check_connection(self) -> bool:
        """Check if Ollama server is running."""
        try:
            response = requests.get(f"{self.base_url}/api/version", timeout=3)
            return response.status_code == 200
        except requests.RequestException:
            return False
    
    def get_available_models(self) -> List[str]:
        """Get list of available models from Ollama."""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                return [model["name"] for model in data.get("models", [])]
            return []
        except requests.RequestException:
            return []
    
    def switch_model(self, model_name: str) -> bool:
        """Switch to a different model."""
        available = self.get_available_models()
        
        # Try exact match first
        if model_name in available:
            self.current_model = model_name
            return True
        
        # Try with :latest suffix
        if f"{model_name}:latest" in available:
            self.current_model = f"{model_name}:latest"
            return True
        
        # Try partial match
        for model in available:
            if model_name in model:
                self.current_model = model
                return True
        
        return False
    
    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []
    
    async def stream_response(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None
    ) -> AsyncGenerator[str, None]:
        """
        Stream response from LLM token by token.
        
        Args:
            prompt: User message
            system_prompt: Optional system message
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate
            
        Yields:
            Token strings as they arrive
        """
        # Build messages
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        
        # Add conversation history
        messages.extend(self.conversation_history)
        
        # Add current prompt
        messages.append({"role": "user", "content": prompt})
        
        # Prepare request payload
        payload = {
            "model": self.current_model,
            "messages": messages,
            "stream": True,
            "options": {
                "temperature": temperature,
            }
        }
        
        if max_tokens:
            payload["options"]["num_predict"] = max_tokens
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{self.base_url}/api/chat",
                    json=payload,
                    timeout=aiohttp.ClientTimeout(total=300)
                ) as response:
                    if response.status != 200:
                        yield f"Error: Server returned status {response.status}"
                        return
                    
                    full_response = ""
                    async for line in response.content:
                        if line:
                            try:
                                chunk = json.loads(line.decode('utf-8'))
                                if chunk.get("done"):
                                    break
                                
                                message = chunk.get("message", {})
                                content = message.get("content", "")
                                
                                if content:
                                    full_response += content
                                    yield content
                                    
                            except json.JSONDecodeError:
                                continue
                    
                    # Save to conversation history
                    self.conversation_history.append({"role": "user", "content": prompt})
                    self.conversation_history.append({"role": "assistant", "content": full_response})
                    
                    # Keep history manageable (last 10 exchanges)
                    if len(self.conversation_history) > 20:
                        self.conversation_history = self.conversation_history[-20:]
                        
        except aiohttp.ClientError as e:
            yield f"Connection error: {str(e)}"
        except asyncio.TimeoutError:
            yield "Request timed out. The model might be too slow or unavailable."
        except Exception as e:
            yield f"Unexpected error: {str(e)}"
    
    async def generate_response(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7
    ) -> str:
        """
        Generate complete response (non-streaming).
        
        Args:
            prompt: User message
            system_prompt: Optional system message
            temperature: Sampling temperature
            
        Returns:
            Complete response text
        """
        response_text = ""
        async for token in self.stream_response(prompt, system_prompt, temperature):
            response_text += token
        return response_text
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get information about current model."""
        try:
            response = requests.post(
                f"{self.base_url}/api/show",
                json={"name": self.current_model},
                timeout=5
            )
            if response.status_code == 200:
                return response.json()
            return {}
        except requests.RequestException:
            return {}


# Singleton instance
_llm_adapter: Optional[LLMAdapter] = None


def get_llm_adapter(
    base_url: str = "http://localhost:11434",
    default_model: str = "llama3:8b",
    console: Optional[Console] = None
) -> LLMAdapter:
    """Get or create LLM adapter instance."""
    global _llm_adapter
    if _llm_adapter is None:
        _llm_adapter = LLMAdapter(base_url, default_model, console)
    return _llm_adapter
