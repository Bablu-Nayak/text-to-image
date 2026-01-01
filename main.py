from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generateimages", methods=["POST"])
def generate_images():
    data = request.get_json()
    prompt = data.get("prompt")

    if not prompt:
        return jsonify({"error": "Prompt missing"}), 400

    result = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        n=1,
        size="auto"
    )

    return jsonify({
        "url": result.data[0].url
    })


if __name__ == "__main__":
    app.run(port=3000, debug=True)
