import os
import sys
import requests
from bs4 import BeautifulSoup
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configuration
WEBSITE_URL = "https://botpenguin.com/"
MODEL_NAME = "gpt-4o-mini" # Cost-effective and powerful
MAX_CONTEXT_LENGTH = 12000 # Limit text to fit context window
MOCK_MODE = os.getenv("MOCK_MODE", "false").lower() == "true"

# Initialize OpenAI Client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def fetch_and_clean_data(url: str) -> str:
    """
    Fetches the website content, extracts text from specific tags, 
    and cleans it for processing.
    """
    print(f"\n[*] Fetching data from: {url}...")
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x4) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Remove unwanted elements
        for script_or_style in soup(["script", "style", "nav", "footer", "header"]):
            script_or_style.decompose()

        # Extract text from relevant tags
        # We target headers and paragraphs to keep the most useful info
        relevant_tags = ['h1', 'h2', 'h3', 'p', 'li']
        lines = []
        for tag in soup.find_all(relevant_tags):
            text = tag.get_text(strip=True)
            if text:
                lines.append(text)

        # Join and limit context size
        full_text = "\n".join(lines)
        return full_text[:MAX_CONTEXT_LENGTH]

    except requests.exceptions.RequestException as e:
        print(f"[!] Error fetching website: {e}")
        return ""

def get_chatbot_response(user_query: str, context: str) -> str:
    """
    Sends the user query and scraped context to OpenAI API.
    """
    if MOCK_MODE:
        return (
            "[MOCK MODE] Since you have no API credits, this is a simulated response. "
            f"Based on the BotPenguin content, I would normally answer your question about '{user_query}'."
        )

    try:
        # System prompt defines the persona and rules
        system_prompt = (
            "You are a Senior Customer Support AI for BotPenguin. "
            "Below is the content scraped from the BotPenguin website. "
            "Answer the user's questions ONLY based on this content. "
            "If the answer is not in the content, politely say you don't know "
            "or suggest contacting support if the content doesn't cover it.\n\n"
            f"--- WEBSITE CONTENT ---\n{context}\n------------------------"
        )

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_query}
            ],
            temperature=0.3, # Low temperature for factual consistency
        )
        return response.choices[0].message.content

    except Exception as e:
        error_msg = str(e)
        if "insufficient_quota" in error_msg:
            return (
                "\n[!] API QUOTA EXCEEDED: Your OpenAI account has run out of credits or reached its limit.\n"
                "    Please check your billing at: https://platform.openai.com/usage"
            )
        elif "rate_limit_exceeded" in error_msg:
            return "[!] RATE LIMIT: You are sending requests too fast. Please wait a moment."
        return f"[!] API Error: {error_msg}"

def main():
    """
    Main entry point for the console-based chatbot.
    """
    # 1. Setup Check
    if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "your_openai_api_key_here":
        print("\n[!] ERROR: OpenAI API Key not found in .env file.")
        print("Please add your key to '.env' as: OPENAI_API_KEY=sk-xxxx")
        return

    # 2. Scrape Website
    scraped_content = fetch_and_clean_data(WEBSITE_URL)
    if not scraped_content:
        print("[!] No content extracted. Exiting.")
        return

    print("[+] Website data processed successfully.")
    print("-" * 50)
    print("Welcome to BotPenguin Assistant! (Type 'exit' or 'quit' to stop)")
    print("-" * 50)

    # 3. Chat Logic Loop
    while True:
        try:
            user_input = input("\nUser: ").strip()
            
            if user_input.lower() in ['exit', 'quit']:
                print("Bot: Goodbye!")
                break
            
            if not user_input:
                continue

            print("Bot is thinking...", end="\r")
            answer = get_chatbot_response(user_input, scraped_content)
            print(f"Bot: {answer}")

        except KeyboardInterrupt:
            print("\nBot: Session ended. Goodbye!")
            break

if __name__ == "__main__":
    main()
