import time
from typing import Dict

# Using a simplified version of my 'LogicGuard' approach
# Keep the LLM away from sensitive actions and ground it in DB facts.

class SupportRouter:
    def __init__(self):
        # In production, I'd swap this for a fine-tuned DistilBERT or a SetFit classifier
        self.intent_map = {
            "AUTH_ISSUE": ["password", "login", "reset", "creds"],
            "HR_INFO": ["leave", "balance", "vacation", "pto"]
        }

    def _get_intent(self, query: str) -> str:
        """Heuristic-based router. Simple, fast, and doesn't hallucinate."""
        query = query.lower()
        for intent, keywords in self.intent_map.items():
            if any(k in query for k in keywords):
                return intent
        return "GENERAL_SUPPORT"

    def _fetch_secure_reset_link(self) -> str:
        # We never handle passwords in the AI layer. 
        # This triggers the existing secure identity workflow.
        return "ACTION: Secure reset email dispatched via SendGrid API."

    def _query_hr_db(self, user_id: str) -> str:
        # Mocking a RAG-style database retrieval
        # Grounding the response in reality so the model doesn't gues a balance
        mock_db = {"USR_123": 14, "USR_456": 5, "USR_BOH": 22}
        balance = mock_db.get(user_id, "N/A")
        return f"DATA_FOUND: User {user_id} has {balance} days remaining."

    def solve_ticket(self, user_id: str, ticket_text: str):
        print(f"\n[SYSTEM] Analyzing ticket: '{ticket_text}'")
        time.sleep(0.5) # Simulate a tiny bit of processing latency
        
        intent = self._get_intent(ticket_text)
        
        if intent == "AUTH_ISSUE":
            return self._fetch_secure_reset_link()
        
        elif intent == "HR_INFO":
            data = self._query_hr_db(user_id)
            return f"BOT_RESPONSE: Hey! I checked the system. {data.split(': ')[1]}"
        
        else:
            return "ACTION: Handing off to human agent. Reason: Intent ambiguous."

#######################################################################################
if __name__ == "__main__":
    bot = SupportRouter()
    
    test_tickets = [
        "I forgot my password, how to reset it?",
        "How to see leave balance?",
        "Help, my login says password is incorrect."
    ]

    for ticket in test_tickets:
        print(bot.solve_ticket("USR_123", ticket))
        print("-" * 40)
#########################################################################################