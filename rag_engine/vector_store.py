import os
import chromadb

from sentence_transformers import SentenceTransformer
from test_parser import parse_test_script

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="teamcenter_tests"
)

# Optional: clear old data
try:
    collection.delete(ids=collection.get()["ids"])
except:
    pass

knowledge_folder = "knowledge_base"

documents = []
metadatas = []
ids = []

counter = 1

for file in os.listdir(knowledge_folder):

    if not file.endswith(".docx"):
        continue

    print("\n===================================")
    print("Reading:", file)

    path = os.path.join(knowledge_folder, file)

    test_cases = parse_test_script(path)

    print("Parsed Test Cases:", len(test_cases))

    if len(test_cases) == 0:
        print("Skipping file (no test cases found).")
        continue

    # Build ONE document from the entire script
    full_document = ""

    for test in test_cases:

        full_document += f"""
Scenario:
{test['scenario']}

Expected:
{test['expected']}

----------------
"""

    documents.append(full_document)

    metadatas.append({
        "source": file
    })

    ids.append(str(counter))

    counter += 1

print("\n===================================")
print("TOTAL DOCUMENTS:", len(documents))
print("TOTAL IDS:", len(ids))
print("===================================")

if len(documents) == 0:
    print("\nERROR:")
    print("No valid documents were extracted.")
    exit()

print("\nGenerating embeddings...")

embeddings = model.encode(documents)

print("Saving into ChromaDB...")

collection.add(
    documents=documents,
    embeddings=[e.tolist() for e in embeddings],
    metadatas=metadatas,
    ids=ids
)

print("\nKnowledge Base Indexed Successfully!")
print("Total Documents Indexed:", len(documents))