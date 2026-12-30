"""Run: python test_bot.py"""
import tickets
from chatbot import HRBot
from nlp import classify, extract_entities

tickets.FILE = tickets.FILE.with_name("test_tickets.json")
tickets.FILE.unlink(missing_ok=True)

assert classify("how many sick leaves do I get") == "leave_policy"
assert classify("when will salary be credited") == "payroll"
assert classify("I want to take leave tomorrow") == "apply_leave"
assert classify("tell me a joke about cricket") is None
assert extract_entities("My name is Ravi, leave on 5 Jan")["name"] == "Ravi"
assert extract_entities("leave on 5 Jan")["dates"] == ["5 Jan"]
bot = HRBot()
assert "HR001" in bot.reply("raise ticket salary is delayed")
assert "Open" in bot.reply("status HR001")
tickets.FILE.unlink()
print("All tests passed")
