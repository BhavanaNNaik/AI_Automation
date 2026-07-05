from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


model = SentenceTransformer("all-MiniLM-L6-v2")


def find_missing_requirements(analysis, test_steps):
    """
    Compare mandatory fields extracted from Jira
    with the retrieved manual test script.
    """

    covered = []
    missing = []

    # Combine all scenarios and expected outputs
    combined_text = ""

    for step in test_steps:

        combined_text += " "

        combined_text += step["scenario"].lower()

        combined_text += " "

        combined_text += step["expected"].lower()

    # Check every mandatory field

    for field in analysis["mandatory_fields"]:

        if field.lower() in combined_text:

            covered.append(field)

        else:

            missing.append(field)

    return covered, missing