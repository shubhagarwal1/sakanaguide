import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

base_url = os.environ["FUGU_BASE_URL"].rstrip("/")
if not base_url.endswith("/v1"):
    base_url = f"{base_url}/v1"

client = OpenAI(api_key=os.environ["FUGU_API_KEY"], base_url=base_url)

# Pick model from CLI arg, default to "fugu". Use "fugu-ultra" for harder tasks.
model = sys.argv[1] if len(sys.argv) > 1 else "fugu"

print(f"\n🐡  Sakana Fugu chat  —  model: {model}")
print("Type your message and press Enter. Commands: /exit, /reset, /model <name>\n")

messages = []

while True:
    try:
        user_input = input("you › ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nbye 👋")
        break

    if not user_input:
        continue
    if user_input in ("/exit", "/quit"):
        print("bye 👋")
        break
    if user_input == "/reset":
        messages = []
        print("(conversation cleared)\n")
        continue
    if user_input.startswith("/model "):
        model = user_input.split(" ", 1)[1].strip()
        print(f"(switched to {model})\n")
        continue

    messages.append({"role": "user", "content": user_input})

    print("fugu › thinking...", end="\r", flush=True)
    try:
        resp = client.chat.completions.create(
            model=model,
            messages=messages,
        )
        reply = resp.choices[0].message.content or ""
    except Exception as e:
        print(f"fugu › [error] {e}\n")
        messages.pop()
        continue

    print(f"fugu › {reply}\n")
    messages.append({"role": "assistant", "content": reply})
