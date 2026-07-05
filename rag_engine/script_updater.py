from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")


def update_test_script(test_steps, mandatory_fields):

    if len(mandatory_fields) == 0:
        return test_steps

    field_text = " ".join(mandatory_fields)

    field_embedding = model.encode([field_text])

    best_index = -1
    best_score = 0

    # Find the step most related to mandatory fields

    for i, step in enumerate(test_steps):

        text = step["scenario"] + " " + step["expected"]

        emb = model.encode([text])

        score = cosine_similarity(
            field_embedding,
            emb
        )[0][0]

        if score > best_score:

            best_score = score
            best_index = i

    print("\nBest Matching Step :", best_index + 1)
    print("Similarity :", round(best_score, 2))

    if best_index == -1:

        return test_steps

    existing_text = (
        test_steps[best_index]["scenario"]
        + " "
        + test_steps[best_index]["expected"]
    ).lower()

    new_fields = []

    for field in mandatory_fields:

        if field.lower() not in existing_text:

            new_fields.append(field)

    if len(new_fields) == 0:

        return test_steps

    addition = ", ".join(new_fields)

    test_steps[best_index]["scenario"] += ", " + addition

    test_steps[best_index]["expected"] = (
        "All mandatory fields should be entered successfully."
    )

    return test_steps