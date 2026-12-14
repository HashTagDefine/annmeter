from string import ascii_lowercase
from flask import Flask, request, jsonify
from thefuzz import fuzz

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def annmeter():
    if request.method == 'POST':
        word = request.form.get("word")
        return f"""
        <p> anncuracy: {fuzz.ratio('ann', ascii_lowercase(word))}% </p>
        <form method="GET" action="/">
        <button type="submit">back</button>
        </form>
        """
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <title> Annmeter </title>
    </head>

    <body>
    <form action="/" method="post">
    <label for="word">Word:</label>
    <input type="text" id="word" name="word" required>
    <button type="submit">Send</button>
    </form>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run()