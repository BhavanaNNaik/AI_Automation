from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

model = SentenceTransformer("all-MiniLM-L6-v2")


def map_relevant_step(requirement, test_steps):

    print("\n===== STEP MAPPER STARTED =====")

    # Embed Jira requirement
    requirement_embedding = model.encode(
        requirement,
        convert_to_tensor=True
    )

    best_step = -1
    best_score = -1

    # Compare requirement with every test step
    for step in test_steps:

        step_text = (
            step["scenario"] + " " +
            step["expected"]
        )

        step_embedding = model.encode(
            step_text,
            convert_to_tensor=True
        )

        score = cos_sim(
            requirement_embedding,
            step_embedding
        ).item()

        print(
            f"Step {step['step_id']} -> {score:.3f}"
        )

        if score > best_score:
            best_score = score
            best_step = step["step_id"]

    print("\nSelected Step:", best_step)
    print("Similarity:", round(best_score, 3))

    return best_step