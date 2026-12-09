import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv() # reads Anthropic_api_key from .env
client = Anthropic()


response = client.messages.create(
    model = "claude-haiku-5-5",
    max_tokens=1000,
    system="You explain US banking regulations in plain English.",
    messages = [{"role": "user", "content": "What is the purpose of the bank Secrecy Act?"}],
)


for block in response.content:
    if block.type == "text":
        print(block.text)

print("\nTokens used - input:", response.usage.input_tokens,
      "output:", response.usage.output_tokens)
print("Stop reason:", response.stop_reason)