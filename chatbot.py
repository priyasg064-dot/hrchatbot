"""Conversation engine: responses, context, fallback. Run: python chatbot.py"""
import re

import tickets
from nlp import DATA, classify, extract_entities, is_negative


class HRBot:
    def __init__(self):
        self.name = None
        self.last_intent = None
        self.awaiting_issue = False

    def reply(self, text):
        text = text.strip()
        if not text:
            return "Please type a question."
        if self.awaiting_issue:
            self.awaiting_issue = False
            if text.lower() == "cancel":
                return "Ticket cancelled."
            return self._ticket(text)

        found = re.search(r"\bHR\d{3,}\b", text, re.I)
        if found:
            t = tickets.status(found.group())
            if not t:
                return "No ticket found with that ID."
            return f"{found.group().upper()}: {t['status']} ({t['priority']} priority), created {t['created']}."

        raised = re.match(r"(?:raise|create|open)\s+(?:a\s+)?ticket\s*(.*)", text, re.I)
        if raised:
            if raised.group(1):
                return self._ticket(raised.group(1))
            self.awaiting_issue = True
            return "Please describe your issue (or type cancel)."

        entities = extract_entities(text)
        if entities["name"]:
            self.name = entities["name"]
        intent = classify(text)
        if intent is None and entities["name"]:
            return f"Nice to meet you, {self.name}. How can I help?"
        if intent is None and self.last_intent == "leave_policy" and "apply" in text.lower():
            intent = "apply_leave"
        if intent is None:
            if is_negative(text):
                self.awaiting_issue = True
                return "I'm sorry you're facing this. Describe the issue and I'll raise a ticket (or type cancel)."
            return "Sorry, I didn't understand. Ask about leave, salary, benefits, holidays, or type 'raise ticket'."

        self.last_intent = intent
        answer = DATA[intent]["response"]
        if intent == "apply_leave" and entities["dates"]:
            answer += f" Date noted: {', '.join(entities['dates'])}."
        if is_negative(text):
            answer += " If this is still a problem, type 'raise ticket'."
        return answer

    def _ticket(self, issue):
        priority = "High" if is_negative(issue) else "Normal"
        tid = tickets.create(issue, priority)
        return f"Ticket {tid} created ({priority} priority). HR will contact you at your work email."


if __name__ == "__main__":
    bot = HRBot()
    print("HR Bot ready. Type 'exit' to quit.")
    while True:
        msg = input("You: ")
        if msg.lower() == "exit":
            break
        print("Bot:", bot.reply(msg))
