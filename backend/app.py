from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Chatbot Backend Running"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    message = data.get("message", "")

    if message.lower() == "hello":
        reply = "Hi! How can I help you?"
    else:
        reply = "You said: " + message

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)