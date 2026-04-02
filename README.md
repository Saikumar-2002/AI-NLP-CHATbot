# BotPenguin AI Console Assistant

A production-ready Python application that scrapes content from `https://botpenguin.com/` and uses OpenAI's GPT models to answer user questions based solely on the website's data.

---

## 🚀 How It Works

This application follows a **Scrape-Analyze-Respond** workflow:

1.  **Data Extraction (Scraping)**:
    *   The script uses `Requests` to fetch the HTML source code of the Target URL.
    *   `BeautifulSoup` parses the HTML and "decomposes" (removes) noise like `<script>`, `<style>`, `<nav>`, and `<footer>` tags.
    *   It extracts high-signal text from `<h1>`, `<h2>`, `<h3>`, `<p>`, and `<li>` tags.

2.  **Context Preparation**:
    *   The extracted text is cleaned of excess whitespace and truncated to fit within the OpenAI context window (optimized for `gpt-4o-mini`).

3.  **Intelligent Querying**:
    *   The user's question is sent to the OpenAI API alongside the cleaned website content.
    *   A custom **System Prompt** ensures the AI acts as a "Senior Support Agent" and only answers based on the provided website data.

4.  **Console Interface**:
    *   A continuous loop allows for a real-time conversation between the User and the Bot.

---

## 🛠 Tech Stack

| Technology | Purpose |
| :--- | :--- |
| **Python 3.x** | Core programming language. |
| **BeautifulSoup4** | Advanced HTML parsing and data extraction. |
| **Requests** | Handling HTTP network requests. |
| **OpenAI API** | Natural Language Processing (GPT-4o-mini). |
| **Python-Dotenv** | Managing sensitive `.env` environment variables. |

---

## 📋 Installation & Setup

### 1. Prerequisites
Ensure you have Python installed. Then, install the required libraries:
```bash
pip install -r requirements.txt
```

### 2. Configuration
Open the **`.env`** file and add your OpenAI API Key:
```text
OPENAI_API_KEY=sk-xxxx...
MOCK_MODE=false
```

> [!TIP]
> If you don't have API credits yet, set `MOCK_MODE=true` to test the scraping and UI logic without hitting the OpenAI API.

### 3. Run the Bot
```bash
python chatbot.py
```

---

## 🛡 Design Decisions & Security

*   **Security**: API Keys are never hardcoded; they are loaded from an external `.env` file to prevent accidental exposure.
*   **Context Efficiency**: We specifically limit the text context to prevent "Token Overflow" errors and keep API costs minimal.
*   **Accuracy**: The bot is programmed to say *"I don't know"* if the answer isn't in the scraped content, preventing it from making up facts.

---

## 📄 License
This project is for educational and professional demonstration purposes.
