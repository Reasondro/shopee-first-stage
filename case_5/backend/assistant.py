from datetime import datetime, timedelta
from typing import Any
from zoneinfo import ZoneInfo

from receipts import find_food, total_spent

from llm import MODEL, client

import json
import sys

# ? what the can model fill in. (reads the descriptions, so they're part of the prompt)
DATES: dict[str,dict[str,str]] = {
    "start": {"type": "string", "description": "First day, like 2026-06-20"},
    "end": {"type": "string", "description": "Last day, included"},}

FOOD:dict[str,dict[str,str]] = {"food": {"type": "string", "description": "One short word, like 'burger' for a hamburger. Leave out for all food."}}

def describe(name: str, about: str, inputs: dict) -> dict:
    parameters:dict[str,Any] = {"type": "object", "properties": inputs, "required": ["start", "end"]}
    return {"type": "function", "function": {"name": name, "description": about, "parameters": parameters}}
TOOLS: list[dict[Any,Any]] = [
    describe("find_food", "Which food was bought, on which day, in which shop, for how much.", DATES | FOOD),
    describe("total_spent", "How much money was spent in total, in rupiah.", DATES),
]
RUN: dict[str,Any] = {"find_food": find_food, "total_spent": total_spent}

def instructions() -> str:
    today = datetime.now(ZoneInfo("Asia/Jakarta")).date()
    return (
        "You answer questions about the user's food receipts. Take every fact from the tools. If they find nothing, say so. "
        "Never add up prices yourself: for a total, use total_spent. Answer in short plain text, without Markdown. "
        f"Today is {today:%A} {today}. Yesterday was {today - timedelta(days=1)}. "
        f"The last 7 days are {today - timedelta(days=6)} to {today}. "
        "A date without a year is the last one that has already passed.")

def ask(question: str) -> str:
    messages = [{"role": "system", "content": instructions()}, {"role": "user", "content": question}]
    for _ in range(5):  # ? every round costs money, so there's an end
        message = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS).choices[0].message
        if not message.tool_calls:
            return message.content
        messages.append(message)
        for call in message.tool_calls:
            result = RUN[call.function.name](**json.loads(call.function.arguments))
            print(call.function.name, call.function.arguments, "->", result)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
    return "I couldn't work that out."


if __name__ == "__main__":
    print(ask(sys.argv[1]))
