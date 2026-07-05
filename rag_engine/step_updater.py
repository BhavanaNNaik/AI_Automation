import ollama
import json


def update_single_step(requirement, step):

    prompt = f"""
You are an expert QA Test Engineer.

You will receive:
1. A Jira requirement.
2. One existing test step.

Your task is to decide whether the requirement requires:

1. UPDATE the existing step
OR
2. INSERT a new step BEFORE the existing step.

If the requirement talks about:
- add
- insert
- before
- after
- additional step
- new step

then generate a NEW step.

Otherwise update the existing step.

Return ONLY valid JSON.

If UPDATE:

{{
    "operation":"update",
    "scenario":"...",
    "expected":"..."
}}

If INSERT:

{{
    "operation":"insert_before",
    "scenario":"...",
    "expected":"..."
}}

JIRA REQUIREMENT

{requirement}

CURRENT STEP

{step}

Return JSON only.
"""

    response = ollama.chat(
        model="tinyllama:latest",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0,
            "top_p": 0.1
        }
    )

    content = response["message"]["content"].strip()

    print("\n===== LLM RAW OUTPUT =====")
    print(content)

    try:
        return json.loads(content)

    except Exception:
        return {
            "operation": "none"
        }