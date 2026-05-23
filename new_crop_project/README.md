# 🌾 AgroAI – Smart Crop Advisor

A Flask-based web application that helps farmers make data-driven decisions by recommending the most suitable crops based on soil parameters and environmental conditions. The app also features a multilingual AI chatbot (AgriBot) powered by Groq's LLaMA model with real-time translation support for English, Hindi, and Bengali.

---

## 📁 Project Structure

```
new_crop_project/
│
├── app.py                          # Main Flask application (routes, chatbot, translation)
│
├── data/
│   ├── Crop_recommendation.csv     # Dataset with N, P, K, temperature, humidity, pH, rainfall
│   └── final_clean.csv             # Cleaned/processed dataset
│
├── templates/
│   ├── index.html                  # Home / landing page
│   ├── about.html                  # About page
│   ├── services.html               # Services page
│   ├── news.html                   # Agricultural news page
│   ├── crop.html                   # Crop information page
│   ├── recommendation.html         # Crop recommendation form & results
│   ├── weather.html                # Weather information page
│   └── chatbot.html                # Integrated chatbot UI
│
├── static/
│   ├── style.css                   # Main stylesheet
│   ├── recommendation.css          # Recommendation page styles
│   ├── services.css                # Services page styles
│   ├── news.css                    # News page styles
│   ├── chatbotstyle.css            # Chatbot widget styles
│   ├── script.js                   # Main JavaScript (navigation, i18n)
│   ├── chatbot.js                  # Chatbot frontend logic
│   ├── default.jpeg                # Default placeholder image
│   └── image/
│       └── farmers.jpg             # Hero section image
│
└── Chatbot/
    ├── chatbot.py                  # Standalone chatbot Flask app
    └── templates/
        └── chatbot.html            # Standalone chatbot template
```

---

## ✨ Features

- **🌱 Crop Recommendation** — Accepts soil parameters (N, P, K, pH) along with auto-fetched weather data (temperature, humidity, rainfall) to suggest the best crop to grow.
- **🤖 AgriBot Chatbot** — An AI-powered agricultural assistant built on Groq's `llama-3.3-70b-versatile` model, giving real-time expert farming advice.
- **🌐 Multilingual Support** — Uses Facebook's `M2M100` translation model to support English, Hindi (`hi`), and Bengali (`bn`), making it accessible to regional farmers.
- **📰 Agricultural News** — A dedicated news section to keep farmers updated.
- **🌦️ Weather Page** — Displays weather information relevant to farming decisions.
- **🛒 Market Price API** — A `/request` endpoint to query commodity prices by state and market.

---

## 🛠️ Tech Stack

| Layer        | Technology                                      |
|--------------|-------------------------------------------------|
| Backend      | Python, Flask, Flask-CORS                       |
| AI Chatbot   | Groq API (`llama-3.3-70b-versatile`)            |
| Translation  | Hugging Face Transformers (`facebook/m2m100_418M`) |
| ML Framework | PyTorch                                         |
| Frontend     | HTML5, CSS3, JavaScript, Font Awesome           |
| Dataset      | CSV (N, P, K, temperature, humidity, pH, rainfall, label) |

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/new_crop_project.git
cd new_crop_project
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install flask flask-cors groq transformers torch
```

> **Note:** Downloading the `facebook/m2m100_418M` model requires an internet connection on first run (~1.8 GB). It will be cached automatically by Hugging Face.

### 4. Set Your API Key

Open `app.py` and replace the placeholder with your actual Groq API key:

```python
client = Groq(api_key="YOUR_GROQ_API_KEY_HERE")
```

> ⚠️ **Security Warning:** Never commit your real API key to a public repository. Use environment variables instead:
> ```python
> import os
> client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
> ```

### 5. Run the Application

```bash
python app.py
```

The app will start at `http://127.0.0.1:5000/`

---

## 🌐 Routes / Pages

| URL              | Description                                 |
|------------------|---------------------------------------------|
| `/`              | Home landing page                           |
| `/about`         | About the project                           |
| `/services`      | Services offered                            |
| `/news`          | Agricultural news feed                      |
| `/crop`          | Crop information browser                    |
| `/weather`       | Weather data page                           |
| `/recommend`     | Crop recommendation form                    |
| `/chat`          | Chatbot API endpoint (POST)                 |
| `/request`       | Market price query (GET)                    |

---

## 📊 Dataset

The `Crop_recommendation.csv` dataset contains the following features:

| Feature       | Description                          | Unit    |
|---------------|--------------------------------------|---------|
| `N`           | Nitrogen content in soil             | mg/kg   |
| `P`           | Phosphorus content in soil           | mg/kg   |
| `K`           | Potassium content in soil            | mg/kg   |
| `temperature` | Average temperature                  | °C      |
| `humidity`    | Relative humidity                    | %       |
| `ph`          | Soil pH value                        | 0–14    |
| `rainfall`    | Annual rainfall                      | mm      |
| `label`       | Recommended crop (target variable)   | —       |

---

## 💬 Chatbot API Usage

**Endpoint:** `POST /chat`

**Request Body (JSON):**
```json
{
  "message": "Which crop is best for clay soil?",
  "language": "en"
}
```

**Supported languages:** `en` (English), `hi` (Hindi), `bn` (Bengali)

**Response:**
```json
{
  "reply": "For clay soil, crops like rice, wheat, and sugarcane tend to perform well..."
}
```

---

## 📌 Notes

- The market price logic in `/request` currently returns dummy/placeholder data. Replace it with a real mandi/market API (e.g., [data.gov.in](https://data.gov.in/)) for production use.
- The `Chatbot/` folder contains a standalone version of the chatbot that can be run independently.
- Make sure `PyTorch` is installed correctly for your platform (CPU or CUDA). See [pytorch.org](https://pytorch.org/) for instructions.

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
