# 💰 Finance Planning Assistant

A Streamlit‑based financial planning tool that helps users:
- Track income and expenses
- Forecast savings growth (nominal vs. real, inflation‑adjusted)
- Simulate debt payoff strategies (snowball vs. avalanche)
- Get rule‑based advisor suggestions
- Ask an AI model for personalized financial advice

---

## 📂 Project Structure
```
financial_plan/
├── backend/        # Core Python modules (budget, savings, debt, advisor, ml, utils)
├── frontend/       # Streamlit app (app.py, charts.py)
├── tests/          # Unit tests
├── data/           # Sample CSVs
├── docs/           # Documentation (assumptions, demo script, QA checklist)
├── requirements.txt
├── README.md
└── .env            # Environment variables (API keys) – not committed
```

---

## ⚙️ Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/YOUR_USERNAME/finance-assistant.git
   cd finance-assistant/financial_plan
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # Windows
   source .venv/bin/activate # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your `.env` file**
   Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

---

## ▶️ Run the App

Start Streamlit:

```bash
streamlit run frontend/app.py
```

Open your browser at [http://localhost:8501](http://localhost:8501).

---

## 🧪 Features

- **Budget Tab**  
  Input income and expenses → see surplus and pie chart breakdown.

- **Savings Tab**  
  Forecast savings growth over time with inflation adjustment.

- **Debt Tab**  
  Simulate payoff strategies (snowball vs. avalanche) and visualize timelines.

- **AI Advisor Tab**  
  - ML model predicts months to reach savings goal.  
  - Rule‑based advisor flags expense hotspots and debt strategies.  
  - External AI (via API key) answers custom questions.

---

## 🧪 Testing

Run unit tests with:

```bash
pytest tests
```

---

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/new-module`)
3. Commit changes (`git commit -m "Add new module"`)
4. Push branch (`git push origin feature/new-module`)
5. Open a Pull Request

---

## 📜 License

MIT License — feel free to use, modify, and share.

---

## 🚀 Demo Script

See `docs/demo_script.md` for a guided 5–7 minute walkthrough of the app.

---

## ⚠️ Notes

- Do **not** commit `.env` or any secrets.  
- Use `.gitignore` to exclude `.venv/`, `.env`, and cache files.  
- This app is for **educational purposes only** — it avoids regulated financial advice.
```

---

