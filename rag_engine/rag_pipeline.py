from sentence_transformers import SentenceTransformer
import chromadb
import json
import re

from requirement_reader import read_requirement
from requirement_analyzer import analyze_requirement
from impact_analyzer import analyze_impact
from gap_analyzer import find_missing_requirements
from script_updater import update_test_script
from step_mapper import map_relevant_step
from step_updater import update_single_step
from word_generator import create_test_script


print("RAG PIPELINE STARTED")


# ==========================
# LOAD MODEL
# ==========================
model = SentenceTransformer("all-MiniLM-L6-v2")


# ==========================
# READ REQUIREMENT
# ==========================
requirement = read_requirement("requirements/JIRA_REQ_001.txt")


# ==========================
# ANALYZE REQUIREMENT
# ==========================
analysis = analyze_requirement(requirement)

print("\n===== ANALYZED REQUIREMENT =====")
print("Action :", analysis["action"])
print("Object :", analysis["object"])

print("\nMandatory Fields")
for field in analysis["mandatory_fields"]:
    print("-", field)


# ==========================
# IMPACT ANALYSIS
# ==========================
impacted_modules = analyze_impact(requirement)

print("\n===== IMPACT ANALYSIS =====")
for module in impacted_modules:
    print("-", module)


print("\n===== JIRA REQUIREMENT =====")
print(requirement)


# ==========================
# CHROMADB SETUP
# ==========================
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection(name="teamcenter_tests")


# ==========================
# RETRIEVAL
# ==========================
requirement_embedding = model.encode(requirement)

result = collection.query(
    query_embeddings=[requirement_embedding.tolist()],
    n_results=1
)


print("\n===== CHROMADB RESULT =====")
print(result)


retrieved_text = result["documents"][0][0]

print("\n===== RETRIEVED KNOWLEDGE =====")
print(retrieved_text)


# ==========================
# PARSE KNOWLEDGE BASE
# ==========================

test_steps = []

blocks = retrieved_text.split("----------------")

for block in blocks:

    lines = [
        line.strip()
        for line in block.split("\n")
        if line.strip()
    ]

    scenario = ""
    expected = ""

    for i in range(len(lines)):

        if lines[i].lower() == "scenario:":
            if i + 1 < len(lines):
                scenario = lines[i + 1]

        elif lines[i].lower() == "expected:":
            if i + 1 < len(lines):
                expected = lines[i + 1]

    if scenario and expected:

        test_steps.append({
            "step_id": len(test_steps) + 1,
            "scenario": scenario,
            "expected": expected
        })


print("\n===== GENERATED DATA =====")

for step in test_steps:
    print(step)

print("\nCOUNT :", len(test_steps))


# ==========================
# GAP ANALYSIS
# ==========================
covered, missing = find_missing_requirements(analysis, test_steps)

print("\n===== GAP ANALYSIS =====")

print("\nCovered Mandatory Fields")
print(covered if covered else "None")

print("\nMissing Mandatory Fields")
print(missing if missing else "None")


# ==========================
# RULE BASED UPDATE (OPTIONAL)
# ==========================
updated_test_steps = update_test_script(
    test_steps,
    analysis["mandatory_fields"]
)


# ==========================
# STEP MAPPER (NEW UPGRADE)
# ==========================
print("\n===== STEP MAPPER STARTED =====")

step_id = map_relevant_step(requirement, updated_test_steps)

print("Selected Step ID:", step_id)


# ==========================
# DETECT OPERATION
# ==========================

requirement_lower = requirement.lower()

if any(word in requirement_lower for word in [
    "add",
    "before",
    "after",
    "insert",
    "new step"
]):
    operation = "insert"

elif any(word in requirement_lower for word in [
    "modify",
    "update",
    "change",
    "replace"
]):
    operation = "update"

else:
    operation = "update"

print("Operation:", operation)


if operation == "insert" and step_id > 0:

    print("\n===== INSERTING NEW STEP =====")

    requirement_lines = [
    line.strip()
    for line in requirement.split("\n")
    if line.strip()
]

    scenario = ""

    for line in requirement_lines:
        
        lower = line.lower()

        if lower.startswith("requirement"):
            continue

        if "mandatory" in lower:
            continue

        if len(line.split()) < 4:
            continue

        scenario = line
        break

    if scenario == "":
        scenario = "Perform requested action"

    expected = "Requested action completed successfully"

    new_step = {
    "step_id": 0,
    "scenario": scenario,
    "expected": expected
}

    

    updated_test_steps.insert(step_id - 1, new_step)

    # Renumber all steps
    for i, step in enumerate(updated_test_steps):
        step["step_id"] = i + 1


elif operation == "update" and step_id > 0:

    print("\n===== UPDATING ONLY ONE STEP =====")

    selected_step = updated_test_steps[step_id - 1]

    updated = update_single_step(requirement, selected_step)

    if updated["operation"] == "update":

        updated_test_steps[step_id - 1]["scenario"] = updated["scenario"]
        updated_test_steps[step_id - 1]["expected"] = updated["expected"]


# ==========================
# FINAL OUTPUT
# ==========================
print("\n===== FINAL TEST SCRIPT =====")

for step in updated_test_steps:
    print(step)


# ==========================
# WORD GENERATION
# ==========================
create_test_script(updated_test_steps)

print("\nWORD FILE GENERATED SUCCESSFULLY")