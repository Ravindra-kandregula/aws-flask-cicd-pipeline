# app.py
from flask import Flask, render_template_string

app = Flask(__name__)

# A clean, modern HTML/CSS template to make it look cool
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Production Flask App</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: #ffffff;
            display: flex;
            justify-content: center;
            align-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .card {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            padding: 30px 50px;
            border-radius: 16px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
            text-align: center;
            border: 1px solid rgba(255, 255, 255, 0.2);
            max-width: 400px;
        }
        h1 {
            margin-top: 0;
            font-size: 2.5rem;
            color: #00f2fe;
            text-shadow: 0 2px 4px rgba(0,0,0,0.2);
        }
        p {
            font-size: 1.1rem;
            color: #e0e0e0;
            line-height: 1.6;
        }
        .badge {
            display: inline-block;
            background-color: #4caf50;
            color: white;
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 1px;
            box-shadow: 0 4px 10px rgba(76, 175, 80, 0.3);
        }
        .footer {
            margin-top: 25px;
            font-size: 0.8rem;
            color: #a0a0a0;
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>Deployment Live!</h1>
        <div class="badge">Status: Success</div>
        <p>Hello Adarsh SSA, Welcome to your upgraded, beautifully styled Flask application running in production.</p>
        <p>Managed via Git and deployed automatically by AWS CodePipeline.</p>
        <div class="footer">App Version 1.1.0</div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
