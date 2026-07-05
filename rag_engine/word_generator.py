from docx import Document
import os
import subprocess



def create_test_script(data):


    file_name = "Generated_Teamcenter_Test_Script.docx"



    doc = Document()



    doc.add_heading(
        "Teamcenter Manual Test Script",
        level=1
    )



    table = doc.add_table(
        rows=1,
        cols=4
    )


    table.style = "Table Grid"



    headers = table.rows[0].cells


    headers[0].text = "Scenario"

    headers[1].text = "Expected Output"

    headers[2].text = "Actual Output"

    headers[3].text = "Pass/Fail"




    for item in data:


        row = table.add_row().cells


        row[0].text = str(
            item["scenario"]
        )


        row[1].text = str(
            item["expected"]
        )


        row[2].text = ""


        row[3].text = ""




    # Save file

    doc.save(
        file_name
    )



    print(
        "Word test script generated"
    )



    # Open automatically

    path = os.path.abspath(
        file_name
    )



    subprocess.Popen(
        ["start", path],
        shell=True
    )