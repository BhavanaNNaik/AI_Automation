from docx import Document



def read_word(path):

    document = Document(path)


    text = []


    # Read normal paragraphs
    for paragraph in document.paragraphs:

        if paragraph.text.strip():

            text.append(paragraph.text)



    # Read tables
    for table in document.tables:


        for row in table.rows:


            row_data = []


            for cell in row.cells:

                row_data.append(cell.text)


            text.append(
                " | ".join(row_data)
            )



    return "\n".join(text)




test_script = read_word(
    "knowledge_base/Scenario.docx"
)



print("===== EXISTING TEST SCRIPT =====")


print(test_script)