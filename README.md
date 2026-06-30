# 🐡 Sakana Fugu CLI

A Claude-style terminal chat for [Sakana Fugu](https://sakana.ai/fugu/) — open it in any repo and chat with the `fugu` / `fugu-ultra` models right from your terminal.

## Quick start

```bash
git clone https://github.com/shubhagarwal1/sakanaguide.git
cd sakanaguide
bash setup.sh          # creates venv, installs deps, asks for your API key, adds the `fugu` command
source ~/.zshrc        # reload your shell
fugu                   # start chatting
```

Get an API key from the [Sakana console → API Keys](https://console.sakana.ai/api-keys), and make sure billing is enabled at [console.sakana.ai/billing](https://console.sakana.ai/billing).

## Usage

```bash
fugu                 # chat with the default "fugu" model
fugu fugu-ultra      # chat with the more powerful model
```

Or without the alias:

```bash
.venv/bin/python chat.py
.venv/bin/python chat.py fugu-ultra
```

### In-chat commands

| Command            | Action                          |
| ------------------ | ------------------------------- |
| `/exit` or `/quit` | leave the chat                  |
| `/reset`           | clear the conversation memory   |
| `/model <name>`    | switch model mid-conversation   |
| `Ctrl+C`           | quit anytime                    |

## Files

| File              | Purpose                                            |
| ----------------- | -------------------------------------------------- |
| `chat.py`         | interactive multi-turn terminal chat               |
| `main.py`         | minimal one-shot example (Responses API)           |
| `setup.sh`        | one-command installer                              |
| `.env`            | your API key + base URL (**git-ignored**)          |
| `.env.example`    | template for the `.env` file                       |
| `requirements.txt`| Python dependencies                                |

## Models

| Model         | Use case                                          |
| ------------- | ------------------------------------------------- |
| `fugu`        | strong performance, low latency — everyday work   |
| `fugu-ultra`  | deeper pool of expert agents for hard problems    |

## Notes

- The API is **OpenAI-compatible** — base URL `https://api.sakana.ai/v1`.
- Never commit your `.env` or paste your API key anywhere public. `.env` is already in `.gitignore`.
