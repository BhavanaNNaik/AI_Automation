import ollama
import json


def update_test_script_with_llm(requirement, test_steps):

    script_text = ""

    for i, step in enumerate(test_steps, 1):
        script_text += f"""
Step {i}
Scenario: {step['scenario']}
Expected: {step['expected']}
----------------------
"""

    prompt = f"""
You are a STRICT JSON generator for test automation.

RULES:
- Output ONLY valid JSON array
- No explanation
- No markdown
- No text before or after JSON

EXAMPLE OUTPUT:
[
  {{
    "scenario": "Login to system",
    "expected": "User should login successfully"
  }}
]

JIRA REQUIREMENT:
{requirement}

TEST STEPS:
{script_text}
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

    return response["message"]["content"]