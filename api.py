from flask import Flask, request, jsonify
from modellain import predict_intent_semantic, get_response
from flask_cors import CORS

app = Flask(__name__)
CORS(app)   # ← BIAR BISA SINKRON DENGAN HTML

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_text = data.get("message", "")

    intent_tag, score = predict_intent_semantic(user_text, return_score=True)
    response = get_response(intent_tag)

    return jsonify({
        "intent": intent_tag,
        "confidence": round(score, 3),
        "response": response
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
