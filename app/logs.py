import json
from pathlib import Path

from pydantic_ai.messages import ToolCallPart

INTERACTIONS_FILE = Path("interactions.jsonl")


def record_interaction(question, answer, messages):
    tool_calls = [
        {"name": part.tool_name, "arguments": part.args}
        for message in messages
        for part in message.parts
        if isinstance(part, ToolCallPart)
    ]
    record = {"question": question, "answer": answer, "tool_calls": tool_calls}
    with INTERACTIONS_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
