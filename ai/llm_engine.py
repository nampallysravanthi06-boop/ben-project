import ollama
import time

def check_ollama_status():
    try:
        ollama.list()
        return True
    except Exception:
        return False

def generate_recommendation(source: str, destination: str, heuristic_route: dict, alerts: list, rag_context: list, is_general_query: bool = False):
    """
    Calls Ollama to generate a user-friendly response.
    """
    MODEL = "llama3.2"
    
    context_str = "\n".join([f"- {c}" for c in rag_context]) if rag_context else "None"
    alerts_str = "\n".join([f"- {a['message']}" for a in alerts]) if alerts else "No active alerts"
    
    if is_general_query:
        # User is just asking a question in the chat interface
        user_question = heuristic_route.get("info", "General question")
        prompt = f"""
        You are an expert AI public transport assistant for Hyderabad.
        User Question: "{user_question}"
        
        Here is the latest database knowledge and active alerts:
        [DB Knowledge]: {context_str}
        [Active Alerts]: {alerts_str}
        
        INSTRUCTIONS:
        1. If the User Question is just a simple greeting (like 'hi', 'hey', 'hello'), simply greet them back. IGNORING the DB Knowledge and Alerts entirely.
        2. Otherwise, answer the User Question accurately using the DB Knowledge and Alerts ONLY if they are relevant.
        3. CRITICAL LIMIT: Give your final answer in 1 or 2 sentences maximum. Do not exceed this length!
        """
    else:
        # User is requesting a specific route from A to B
        prompt = f"""
        You are an AI transit assistant. The user is traveling from '{source}' to '{destination}'.

        Algorithmic Route: {heuristic_route}
        Current Alerts: {alerts_str}
        Context: {context_str}

        INSTRUCTIONS:
        Recommend how the user should take this journey. Focus only on disruptions if they exist on their route.
        CRITICAL: Limit your response to 2 sentences maximum. Do not ramble.
        """
    
    try:
        response = ollama.chat(model=MODEL, messages=[
            {
                'role': 'system',
                'content': 'You are a highly efficient CPU-based Public Transport AI. Answer in maximum 2 sentences.'
            },
            {
                'role': 'user',
                'content': prompt
            }
        ])
        
        return response['message']['content']
    
    except Exception as e:
        return f"AI Engine is currently unreachable. Error: {str(e)}."
