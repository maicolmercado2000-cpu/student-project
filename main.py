
from flask import Flask
from endpoints import api_bp

app = Flask(__name__)
app.register_blueprint(api_bp)

# Student information
student_name = "Rosa Rodriguez"
student_code = "STU-001"
training_program = "ingenieria de sistemas"
institution = "universidad libre"
project_name = "Student Project"

print("STUDENT INFORMATION")
print("Name:", student_name)
print("Student code:", student_code)
print("Program:", training_program)
print("Institution:", institution)
print("Project:", project_name)


@app.get("/")
def read_root():
    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Student Project</title>
        <style>
            body {
                margin: 0;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                background: #171329;
                color: white;
                font-family: Arial, sans-serif;
            }
            .container {
                background: #282044;
                padding: 40px;
                border-radius: 18px;
                width: 85%;
                max-width: 550px;
                box-shadow: 0 10px 35px #0005;
            }
            h1 {
                color: #c4a5ff;
                text-align: center;
            }
            p {
                font-size: 17px;
                padding: 10px;
                border-bottom: 1px solid #51446e;
            }
            strong {
                color: #d6c3ff;
            }
            footer {
                text-align: center;
                color: #b9abcF;
                margin-top: 25px;
            }
        </style>
    </head>
    <body>
        <main class="container">
            <h1>Student Information</h1>
            <p><strong>Name:</strong> STUDENT_NAME</p>
            <p><strong>Student Code:</strong> STUDENT_CODE</p>
            <p><strong>Training Program:</strong> TRAINING_PROGRAM</p>
            <p><strong>Institution:</strong> INSTITUTION</p>
            <p><strong>Project:</strong> PROJECT_NAME</p>
            <footer>Student Project | Python and Flask</footer>
        </main>
    </body>
    </html>
    """

    html = html.replace("STUDENT_NAME", student_name)
    html = html.replace("STUDENT_CODE", student_code)
    html = html.replace("TRAINING_PROGRAM", training_program)
    html = html.replace("INSTITUTION", institution)
    html = html.replace("PROJECT_NAME", project_name)

    return html


