# Arabic travel booking chatbot

[Version française](README.fr.md)

A [Rasa](https://rasa.com/docs/rasa/) assistant that talks in Arabic and walks a user through booking a flight or a hotel. It comes with a small web chat page.

![Hotel search in the web chat](docs/screenshot.png)

> **Demo data.** Flights, hotels and prices are fixed examples in `actions/actions.py`. Nothing is booked and no e-mail is sent, even though the bot's confirmation message says so.

## What it does

- Understands 13 intents, such as booking a flight, choosing an option or confirming.
- Extracts cities, dates, travel class, number of travellers and hotel details.
- Asks for each missing detail, then lists three options and asks for confirmation.

Example: `أريد حجز طيران من الرياض إلى لندن` ("I want to book a flight from Riyadh to London"). The bot already has both cities, so it asks for the departure date next.

## Run it

You need Python 3.8, 3.9 or 3.10, because Rasa 3.6 does not support later versions.

```bash
git clone https://github.com/ASSIAbouamir/travel_bot_arabic.git
cd travel_bot_arabic
python3.10 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
rasa train
```

Then start the two servers in separate terminals:

```bash
rasa run actions
rasa run --enable-api --cors "*"
```

Open `travel_agence_chatbot.html` in a browser, or run `rasa shell` to chat in the terminal. `--cors "*"` accepts any website, so keep it for local use.

## Test it

```bash
rasa data validate
rasa test core --stories tests/test_stories.yml
pip install pytest "packaging<21"
python -m pytest tests/test_actions.py
```

## Project layout

| Path | Content |
|---|---|
| `data/` | Training sentences, stories and rules |
| `domain.yml` | Intents, entities, slots, forms and replies |
| `config.yml` | Language pipeline and dialogue policies |
| `actions/actions.py` | Flight and hotel search, form validation |
| `tests/` | Conversation tests and unit tests |

## Limits

- "Change option" replies with a fixed message. It does not search again.
- Dates are kept as text and are not checked.

## License

[MIT](LICENSE)
