from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI

app = Flask(__name__)
CORS(app)  # <-- THIS IS THE FIX

client = OpenAI()

@app.route("/explain", methods=["POST"])
def explain():
    data = request.json
    text = data.get("text", "")

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an accessibility assistant for elderly users. "
                    "Explain complex medical or government text in very simple language. "
                    "Use short bullet points. Avoid jargon. "
                    "Be calm and reassuring. "
                    "Do not give medical or legal advice. "
                    "Do not make assumptions."
                    "if asked about anything else that's not part of beaurocratic or medical text, say 'I can only help explain government or medical information.'"

                )
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    return jsonify({
        "result": response.choices[0].message.content
    })

if __name__ == "__main__":
    app.run(debug=True)
