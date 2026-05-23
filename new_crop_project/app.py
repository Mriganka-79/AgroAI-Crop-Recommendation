from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from groq import Groq
from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer
import torch

# ----------------- Flask App -----------------
app = Flask(__name__)
CORS(app)  # enable cross-origin for chatbot

# ----------------- Groq Chatbot -----------------
client = Groq(api_key="gsk_S1XFOrFZ4mr...")  # <-- Replace with your key

# ----------------- M2M100 Translation -----------------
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

# ----------------- Website Routes -----------------
@app.route("/")
def home():
    return render_template("index.html")  # main landing page with chatbot integrated

@app.route("/news")
def news():
    return render_template("news.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/weather")
def weather():
    return render_template("weather.html")

@app.route("/recommend")
def recommendation():
    return render_template("recommend.html")

@app.route("/crop")
def crop():
    return render_template("crop.html")

# ----------------- Chatbot Route -----------------
@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message")
    lang = data.get("language", "en")  # en, hi, bn

    try:
        # Translate user input to English
        user_message_en = translate(user_message, src_lang=lang, tgt_lang="en") if lang != "en" else user_message

        # Get response from Groq
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are AgriBot, a helpful agriculture expert providing practical advice to farmers."},
                {"role": "user", "content": user_message_en}
            ]
        )
        reply_en = response.choices[0].message.content

        # Translate reply back to user language
        reply = translate(reply_en, src_lang="en", tgt_lang=lang) if lang != "en" else reply_en

    except Exception as e:
        reply = f"⚠️ Error: {str(e)}"

    return jsonify({"reply": reply})

# ----------------- Market API Route -----------------
@app.route("/request", methods=["GET"])
def market_request():
    commodity = request.args.get("commodity")
    state = request.args.get("state")
    market = request.args.get("market")

    if not commodity or not state or not market:
        return jsonify({"error": "Missing parameters"}), 400

    # Dummy price logic
    price = 1200 if commodity.lower() == "potato" else 1000
    return jsonify({
        "commodity": commodity,
        "state": state,
        "market": market,
        "price": price
    })

# ----------------- Run Flask -----------------
if __name__ == "__main__":
    app.run(debug=True)
