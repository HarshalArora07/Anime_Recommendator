from flask import Flask, render_template, request
import csv

app = Flask(__name__)

# Load anime data
def load_anime():
    anime_list = []
    with open("anime_data.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            anime_list.append(row)
    return anime_list

anime_data = load_anime()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    genre = request.form["genre"]
    rating = int(request.form["rating"])
    length = request.form["length"]

    # Filter logic
    filtered = [
        anime for anime in anime_data
        if anime["genre"] == genre
        and int(anime["rating"]) >= rating
        and anime["length"] == length
    ]

    if filtered:
        result = filtered[0]["name"]
    else:
        result = "No anime found. Try different inputs."

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)