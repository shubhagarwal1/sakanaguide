import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

base_url = os.environ["FUGU_BASE_URL"].rstrip("/")
if not base_url.endswith("/v1"):
    base_url = f"{base_url}/v1"

client = OpenAI(
    api_key=os.environ["FUGU_API_KEY"],
    base_url=base_url,
)

# Responses API (recommended). Models: "fugu" or "fugu-ultra".
response = client.responses.create(
    model="fugu",
    input="In one sentence, explain what Sakana Fugu is.",
)

print(response.output_text)
