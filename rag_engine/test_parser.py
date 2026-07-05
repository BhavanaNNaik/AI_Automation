from docx import Document


# Different companies use different names for the same columns

SCENARIO_HEADERS = {
    "scenario",
    "test step",
    "step",
    "action",
    "activity",
    "procedure",
    "operation"
}

EXPECTED_HEADERS = {
    "expected",
    "expected output",
    "expected result",
    "excepted output",
    "validation",
    "result",
    "outcome"
}


def normalize(text):
    return " ".join(text.lower().strip().split())


def parse_test_script(path):

    document = Document(path)

    test_cases = []

    for table in document.tables:

        if len(table.rows) == 0:
            continue

        headers = [
            normalize(cell.text)
            for cell in table.rows[0].cells
        ]

        scenario_col = None
        expected_col = None

        # Automatically detect columns
        for i, header in enumerate(headers):

            if header in SCENARIO_HEADERS:
                scenario_col = i

            if header in EXPECTED_HEADERS:
                expected_col = i

        # Skip tables that don't contain required columns
        if scenario_col is None or expected_col is None:
            continue

        # Read all rows
        for row in table.rows[1:]:

            cells = [
                cell.text.strip()
                for cell in row.cells
            ]

            if len(cells) <= max(scenario_col, expected_col):
                continue

            scenario = cells[scenario_col]
            expected = cells[expected_col]

            if scenario == "" or expected == "":
                continue

            test_cases.append({
                "scenario": scenario,
                "expected": expected
            })

    return test_cases