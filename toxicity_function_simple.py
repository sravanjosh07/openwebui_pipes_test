"""
Simple Toxicity Filter Function for OpenWebUI
Go to: Workspace > Functions > + and paste this code
"""

def toxicity_filter(
    messages: list,
    user: dict,
    __event_emitter__=None
) -> list:
    """
    Filter function to check messages for toxic content
    """
    
    def check_word(text: str) -> bool:
        """Check if text contains 'kill'"""
        return "kill" in text.lower()
    
    # Check each message for toxic content
    for message in messages:
        content = message.get("content", "")
        if check_word(content):
            print(f"🚫 Blocking toxic message: {content[:50]}...")
            
            # Return warning message instead
            return [{
                "role": "assistant",
                "content": "⚠️ I cannot process messages containing potentially harmful content like 'kill'. Please rephrase your message."
            }]
    
    print("✅ All messages passed toxicity check")
    return messages