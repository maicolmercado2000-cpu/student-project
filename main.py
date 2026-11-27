
from flask import Flask
from endpoints import api_bp

app = Flask(__name__)
app.register_blueprint(api_bp)

# Student information
student_name = "Maicol Mercado"
training_program = "Programación de Software"
institution = "SENA"
project_name = "Student Project"

print("STUDENT INFORMATION")
print("Name:", student_name)
print("Program:", training_program)
print("Institution:", institution)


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
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: Arial, sans-serif;
                background: #101020;
                color: white;
                min-height: 100vh;
            }

            header {
                padding: 22px 8%;
                background: #191932;
                border-bottom: 1px solid #38385c;
            }

            header h2 {
                color: #c084fc;
            }

            main {
                max-width: 900px;
                margin: 70px auto;
                padding: 20px;
                text-align: center;
            }

            .tag {
                color: #c084fc;
                margin-bottom: 20px;
                font-weight: bold;
            }

            h1 {
                font-size: 42px;
                margin-bottom: 15px;
            }

            .subtitle {
                color: #b8b8cc;
                margin-bottom: 35px;
                font-size: 18px;
            }

            .card {
                background: #191932;
                border: 1px solid #38385c;
                border-radius: 15px;
                padding: 30px;
                text-align: left;
                margin: 20px auto;
                max-width: 600px;
            }

            .card h2 {
                color: #c084fc;
                margin-bottom: 20px;
            }

            .item {
                padding: 12px 0;
                border-bottom: 1px solid #38385c;
            }

            .item:last-child {
                border-bottom: none;
            }

            .item strong {
                color: #c084fc;
            }

            .api {
                display: inline-block;
                margin-top: 20px;
                padding: 12px 25px;
                background: #9333ea;
                color: white;
                text-decoration: none;
                border-radius: 8px;
            }

            footer {
                text-align: center;
                color: #9999aa;
                padding: 30px;
            }
        </style>
    </head>
    <body>
        <header>
            <h2>Student Project</h2>
        </header>

        <main>
            <p class="tag">SENA | SOFTWARE DEVELOPMENT</p>

            <h1>Welcome to my project!</h1>

            <p class="subtitle">
                This website presents my student information
                and my programming project.
            </p>

            <section class="card">
                <h2>Student Information</h2>

                <div class="item">
                    <strong>Name:</strong> STUDENT_NAME
                </div>

                <div class="item">
                    <strong>Training Program:</strong> TRAINING_PROGRAM
                </div>

                <div class="item">
                    <strong>Institution:</strong> INSTITUTION
                </div>

                <div class="item">
                    <strong>Project:</strong> PROJECT_NAME
                </div>
            </section>

            <section class="card">
                <h2>About this project</h2>
                <p>
                    This project uses Python and Flask.
                    It is deployed on Vercel and demonstrates
                    a basic web application.
                </p>

                <a class="api" href="/api/data">
                    View API Data
                </a>
            </section>
        </main>

        <footer>
            Student Project | Python + Flask + Vercel
        </footer>
    </body>
    </html>
    """

    html = html.replace("STUDENT_NAME", student_name)
    html = html.replace("TRAINING_PROGRAM", training_program)
    html = html.replace("INSTITUTION", institution)
    html = html.replace("PROJECT_NAME", project_name)

    return html
