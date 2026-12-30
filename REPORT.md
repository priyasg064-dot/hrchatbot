# Project Report: HR Assistant Chatbot
by priyadarshini s g
## Objective
Give employees quick answers to common HR questions and a way to escalate issues.

## Design
User input -> preprocessing -> intent classification and entity extraction -> response or ticket.

| File | Role |
|---|---|
| hr_data.json | Knowledge base and intent patterns |
| nlp.py | Tokenizing, stemming, TF-IDF matching, entities, sentiment |
| chatbot.py | Conversation engine, context, fallback |
| tickets.py | Ticket creation and status (JSON storage) |
| test_bot.py | Automated checks |

## Testing
`test_bot.py` checks intents, fallback, entities and the ticket flow.

## Limitations
Sample policies, very simple stemming, keyword-based sentiment, limited context,
English only, terminal interface, no login. No real email is sent to HR.

## Future work
Web interface, more training phrases, database storage, email and multi-language support.
