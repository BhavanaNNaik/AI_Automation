from sentence_transformers import SentenceTransformer

import chromadb


from requirement_reader import read_requirement



model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)



# Read Jira requirement

requirement = read_requirement(
    "requirements/JIRA_REQ_001.txt"
)



print("===== JIRA REQUIREMENT =====")

print(requirement)




# Convert requirement to embedding

embedding = model.encode(
    requirement
)




# Load persistent Chroma

client = chromadb.PersistentClient(
    path="chroma_db"
)



collection = client.get_collection(
    name="teamcenter_tests"
)




# Search knowledge

result = collection.query(

    query_embeddings=[
        embedding.tolist()
    ],

    n_results=5

)




print("\n===== RETRIEVED TEST KNOWLEDGE =====")



for doc in result["documents"][0]:

    print("----------------")

    print(doc)