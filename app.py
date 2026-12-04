from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "안녕하세요! 저의 첫 Docker 앱입니다."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)