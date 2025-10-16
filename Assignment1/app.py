from flask import Flask

app = Flask(__name__, static_url_path='/public', static_folder='public')

@app.get("/")
def index():
    return "Welcome to Pabisa REST API!"

@app.get("/api/v1/cat")
def get_cat():
    cat = [{
        "cat_id": "gedas",
        "name": "Mittens",
        "birthdate": "2013-03-13",
        "weight": 8,
        "owner": "sapkota pabisa",
        "image": "https://i.ytimg.com/vi/6L-iB7FTpPo/hq720.jpg?sqp=-oaymwEhCK4FEIIDSFryq4qpAxMIARUAAAAAGAElAADIQj0AgKJD&rs=AOn4CLACmgeOO-AJgnhsXV-4Dg0GjLOpyg"
    }]
    return cat


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)