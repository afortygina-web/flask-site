import webbrowser
from threading import Timer
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
        <body style="font-family: Arial; text-align: center; margin-top: 50px; background-color: #f0f0f0;">
            <h1 style="color: #2c3e50;">Мой первый сайт на Flask работает!</h1>
            <p style="font-size: 20px;">Запущено прямо из EXE-файла.</p>
        </body>
    </html>
    """

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

if __name__ == '__main__':
    Timer(1, open_browser).start()
    app.run(port=5000)