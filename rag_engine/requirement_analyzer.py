import re


def analyze_requirement(requirement):
    """
    Analyze Jira requirement.

    Extract:
    - Action
    - Object
    - Mandatory Fields
    """

    action = "Unknown"
    obj = "Unknown"
    mandatory_fields = []

    requirement_lower = requirement.lower()


    # -------------------------
    # Detect Action
    # -------------------------

    actions = [

        "create",
        "update",
        "delete",
        "modify",
        "revise",
        "release",
        "save",
        "edit"

    ]

    for a in actions:

        if a in requirement_lower:

            action = a.capitalize()

            break


    # -------------------------
    # Detect Object
    # -------------------------

    objects = [

        "engineering item",
        "change notice",
        "item",
        "cn",
        "document",
        "dataset",
        "workflow",
        "bom",
        "revision"

    ]

    for o in objects:

        if o in requirement_lower:

            obj = o.title()

            break


    # -------------------------
    # Extract Mandatory Fields
    # -------------------------

    lines = requirement.splitlines()

    capture = False

    for line in lines:

        text = line.strip()

        if text == "":
            continue

        if not capture:

            if "mandatory" in text.lower():

                capture = True

            continue


        # Stop if another section starts

        if text.lower().startswith("expected"):

            break

        if text.lower().startswith("scenario"):

            break

        if text.lower().startswith("note"):

            break

        mandatory_fields.append(text)


    return {

        "action": action,

        "object": obj,

        "mandatory_fields": mandatory_fields

    }