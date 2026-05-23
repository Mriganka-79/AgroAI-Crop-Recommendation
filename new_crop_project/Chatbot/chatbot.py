from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from groq import Groq
from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer
import torch

# ----------------- Flask App -----------------
app = Flask(__name__)
CORS(app)

# ----------------- Groq Chatbot -----------------
client = Groq(api_key="gsk_S1XFOrFZ4mr...") # <-- Replace with your Groq API key

# ----------------- M2M100 Translation (no login needed) -----------------
model_name = "facebook/m2m100_418M"
tokenizer = M2M100Tokenizer.from_pretrained(model_name)
model = M2M100ForConditionalGeneration.from_pretrained(model_name)

def translate(text, src_lang="en", tgt_lang="en"):
    """
    Translate `text` from `src_lang` to `tgt_lang`.
    Supports: en, hi, bn
    """
    tokenizer.src_lang = src_lang
    encoded = tokenizer(text, return_tensors="pt")
    with torch.no_grad():
        generated_tokens = model.generate(
            **encoded,
            forced_bos_token_id=tokenizer.get_lang_id(tgt_lang)
        )
    return tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)[0]

# ----------------- Flask Routes -----------------
@app.route("/")
def home():
    return render_template("chatbot.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message")
    lang = data.get("language", "en")  # en, hi, bn

    try:
        # Translate user input to English for Groq
        user_message_en = translate(user_message, src_lang=lang, tgt_lang="en") if lang != "en" else user_message

        # Get Groq chatbot response
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are AgriBot, a helpful agriculture expert providing practical advice to farmers."},
                {"role": "user", "content": user_message_en}
            ]
        )
        reply_en = response.choices[0].message.content

        # Translate reply to user language
        reply = translate(reply_en, src_lang="en", tgt_lang=lang) if lang != "en" else reply_en

    except Exception as e:
        reply = f"⚠️ Error: {str(e)}"

    return jsonify({"reply": reply})

# ----------------- Run Flask -----------------
if __name__ == "__main__":
    app.run(debug=True)
