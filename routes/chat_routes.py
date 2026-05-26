from flask import Blueprint, request, jsonify
from services.ollama_service import generate_answer
from config import chats_collection
from datetime import datetime


chat_bp = Blueprint("chat_bp", __name__)

@chat_bp.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_query = data.get("query", "")

    if not user_query:
        return jsonify({"error": "Query is required"}),400

    answer =generate_answer(user_query)

    chat_doc = {
        "query": user_query,
        "answer": answer,
        "created_at": datetime.utcnow()
    }
    chats_collection.insert_one(chat_doc)

    return jsonify({
        "query": user_query,
        "answer": answer
    })