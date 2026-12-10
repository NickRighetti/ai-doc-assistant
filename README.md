# ai-doc-assistant

This project is an API that answers questions about documents using AI. Right now it answers general questions through Claude. Next I will make it answer from my own documents using RAG. I'm building this to learn about RAG and how APIs work.

## Status

- [x] FastAPI app running
- [x] `/ask` endpoint that answers questions using Claude
- [ ] Answer questions from my own documents (RAG) with citations
- [x] Log questions and answers to a SQL database
- [ ] Test accuracy, speed and cost
- [ ] Deploy to my home lab

## Tech

Python, FastAPI, Claude API, Git, SQLite

## How to run it

```bash
git clone https://github.com/NickRighetti/ai-doc-assistant.git
cd ai-doc-assistant
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file with your own key:

```
ANTHROPIC_API_KEY=your-key-here
```

Then start the server:

```bash
fastapi dev main.py
```

Open `http://127.0.0.1:8000/docs` to try the `/ask` endpoint.

The SQLite database (`asks.db`) is created automatically the first time the app runs.