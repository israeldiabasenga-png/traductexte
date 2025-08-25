# app_text.py
from flask import Flask, request, jsonify
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route("/translate_text", methods=["POST"])
def translate_text():
    try:
        data = request.get_json()
        text = data.get("text")
        target_lang = data.get("lang", "fr")  # défaut: français

        if not text:
            return jsonify({"error": "Texte manquant"}), 400

        translated = GoogleTranslator(source="auto", target=target_lang).translate(text)

        return jsonify({
            "original_text": text,
            "translated_text": translated,
            "target_lang": target_lang
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
