from flask import Flask
from flask_cors import CORS
from routes.chat_routes import chat_bp

app = Flask(__name__)
CORS(app)
app.register_blueprint(chat_bp, url_prefix="/api")
@app.route("/health", methods=["GET"])
def health():
    return {"status": "ok", "message": "QueryBridge backend is running"}


if __name__ == "__main__":
    app.run(debug=True)