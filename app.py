from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return {
        "status": "success",
        "message": "Hello Adarsh SSA, Welcome to your Upgraded Production-Ready Flask App!",
        "version": "1.0.0"
    }, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
