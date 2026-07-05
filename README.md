# Terminal ChatterBot Client (Django + ChatterBot)

A terminal chat client built with Django and ChatterBot. The bot's
learned conversation data is stored through Django's ORM
(`chatterbot.ext.django_chatterbot`), and a custom Django management
command (`chat`) provides the terminal input/output loop.

This was built and tested with **Python 3.12**, **Django 6.0.6**, and
**ChatterBot 1.2.14** (the actively maintained release line, restarted
in 2025 — do not confuse this with the abandoned 2020-era `chatterbot`
package many older tutorials reference).

---

## 1. Install Python (you currently have none installed)

On macOS, the easiest way is [Homebrew](https://brew.sh):

```bash
# Install Homebrew if you don't have it yet
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3.12
brew install python@3.12

# Confirm it's on your PATH
python3.12 --version
```

## 2. Clone/download this project, then create a virtual environment

```bash
cd path/to/chatbot_project
python3.12 -m venv venv
source venv/bin/activate
```

You'll know it worked because your terminal prompt will show `(venv)`
at the start of the line.

## 3. Install dependencies from the manifest file

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Download the spaCy English language model (one-time step)

ChatterBot uses spaCy for part-of-speech tagging. This model is a
separate ~13 MB download, not a pip package, so it needs its own
command:

```bash
python -m spacy download en_core_web_sm
```

## 5. Run Django's migrations

This creates the local SQLite database and the tables ChatterBot uses
to store its learned statements/responses:

```bash
python manage.py migrate
```

## 6. Start chatting

```bash
python manage.py chat
```

The first time you run this, it will train the bot on ChatterBot's
English greetings/conversations corpus (takes a few seconds), then
drop you into the chat loop:

```
Training the bot on the English corpus, please wait...
Training complete!
Chat with the bot below. Type 'quit' to exit.
user: Good morning! How are you doing?
bot: I am doing very well, thank you for asking.
user: You're welcome.
bot: Do you like hats?
user: quit
bot: Goodbye!
```

Type `quit`, `exit`, or `bye` at any time to end the session.

Subsequent runs skip training automatically (the bot already has
data in `db.sqlite3`), so they start instantly. Pass `--retrain` to
force retraining:

```bash
python manage.py chat --retrain
```

---

## Project structure

```
chatbot_project/
├── manage.py
├── requirements.txt          # manifest file
├── chatbot_project/
│   ├── settings.py           # INSTALLED_APPS + CHATTERBOT config
│   ├── urls.py
│   └── wsgi.py / asgi.py
└── terminalchat/
    ├── management/
    │   └── commands/
    │       └── chat.py       # the terminal client itself
    ├── models.py
    └── ...
```

## Notes on packaging quirks (documented for the write-up)

ChatterBot 1.2.14's published dependency list is missing two packages
it actually imports at runtime: `click` (needed by spaCy's CLI module)
and `PyYAML` (needed to parse the corpus training files). Both are
pinned explicitly in `requirements.txt` so a clean install doesn't hit
`ModuleNotFoundError`. This is a known gap in the current release, not
a mistake in this project's setup.

## Submitting to GitHub

```bash
git init
git add .
git commit -m "Terminal chat client with Django and ChatterBot"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

(`env/` and `db.sqlite3` are already excluded via `.gitignore`, so
your repo stays small and reproducible from `requirements.txt`.)
