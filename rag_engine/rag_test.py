from requirement_reader import read_requirement

from word_reader import read_word

from chunker import create_chunks



requirement = read_requirement(
    "requirements/JIRA_REQ_001.txt"
)



knowledge = read_word(
    "knowledge_base/Scenario.docx"
)



chunks = create_chunks(
    knowledge
)



print("===== REQUIREMENT =====")

print(requirement)



print("\n===== KNOWLEDGE CHUNKS =====")



for chunk in chunks:

    print("----------------")

    print(chunk)