"""
Complete Toxicity Checker Pipeline for OpenWebUI Functions
Copy this entire code and paste it into: Workspace > Functions > Add Function
"""

from typing import List, Dict, Any
from pydantic import BaseModel, Field


def check_word(text_to_check: str) -> bool:
    """Return True if 'kill' appears (case-insensitive)."""
    return "kill" in (text_to_check or "").lower()


class Pipeline:
    """
    Basic toxicity checking pipeline for OpenWebUI
    Filters messages and blocks toxic content
    """
    
    class Valves(BaseModel):
        """
        Configuration options for the pipeline
        """
        enabled: bool = Field(default=True, description="Enable toxicity checking")
        block_message: str = Field(
            default="Sorry, I cannot process messages containing potentially harmful content.",
            description="Message to show when toxic content is detected"
        )
    
    def __init__(self):
        """Initialize the pipeline with default valve settings"""
        self.name = "Toxicity Checker"
        self.valves = self.Valves()
    
    def on_startup(self):
        """Called when the pipeline starts up"""
        print(f"Toxicity Checker Pipeline starting up")
    
    def on_shutdown(self):
        """Called when the pipeline shuts down"""
        print("Toxicity Checker Pipeline shutting down")
    
    def inlet(self, body: Dict[str, Any], user: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Process incoming messages before they reach the model
        This is where we check for toxicity
        """
        if not self.valves.enabled:
            return body
        
        messages = body.get("messages", [])
        
        # Check each message for toxic content
        for message in messages:
            content = message.get("content", "")
            if check_word(content):
                print(f"Toxic content detected: {content[:50]}...")
                # Replace the entire body with an error response
                return {
                    "messages": [
                        {
                            "role": "assistant",
                            "content": self.valves.block_message
                        }
                    ]
                }
        
        # If no toxic content, return original body
        return body
    
    def outlet(self, body: Dict[str, Any], user: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Process outgoing messages after the model responds
        Can be used to filter model responses as well
        """
        if not self.valves.enabled:
            return body
        
        # Check model response for toxic content
        messages = body.get("messages", [])
        for message in messages:
            if message.get("role") == "assistant":
                content = message.get("content", "")
                if check_word(content):
                    print(f"Toxic response detected from model: {content[:50]}...")
                    message["content"] = self.valves.block_message
        
        return body