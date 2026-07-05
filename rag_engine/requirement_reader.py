def read_requirement(path):

    with open(path, "r", encoding="utf-8") as file:

        content = file.read()

    return content



requirement = read_requirement(
    "requirements/JIRA_REQ_001.txt"
)


print("===== JIRA REQUIREMENT =====")

print(requirement)