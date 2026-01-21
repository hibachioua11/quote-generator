from flask import Flask, render_template
import random

app = Flask(__name__)

def load_quotes():
    quotes = []
    with open("quotes.txt", "r", encoding="utf-8") as file:
        for line in file:
            text, author, category = line.strip().split("|")
            quotes.append({
                "text": text,
                "author": author,
                "category": category
            })
    return quotes

@app.route("/")
def home():
    quotes = load_quotes()
    quote = random.choice(quotes)
    return render_template("index.html", quote=quote)

if __name__ == "__main__":
    app.run()