import os
import openai
from openai import OpenAI
import gradio as gr
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
client = OpenAI(api_key = os.getenv("OPENAI_API_KEY"))  # Make sure OPENAI_API_KEY is in your environment or .env

def analyze_sentiment(text, language="English"):
    """
    Uses OpenAI to classify sentiment as Positive, Negative, or Neutral and highlight contributing words.
    """
    prompt = f"""
    Analyze the sentiment of the following text written in {language}.
    1. Classify the overall sentiment as Positive, Negative, or Neutral.
    2. Highlight key words/phrases that contribute to this sentiment.

    Text:
    \"{text}\"
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4",  # or "gpt-4" if you have access
            messages=[
                {"role": "system", "content": "You are a helpful sentiment analysis assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"Error: {str(e)}"

# Create Gradio interface
interface = gr.Interface(
    fn=analyze_sentiment,
    inputs=gr.Textbox(lines=3, placeholder="Enter a sentence for sentiment analysis"),
    outputs=gr.Textbox(label="Sentiment Result"),
    title="AI-Powered Sentiment Analyzer",
    description="Enter a sentence, and OpenAI will classify its sentiment and highlight influential words."
)

# Launch the app
if __name__ == "__main__":
    interface.launch()
