import fitz  # PyMuPDF
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)


def extract_text_from_pdf(uploaded_file):
    """
    Extract text from a PDF file.
    """
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")

    text = ""
    for page in doc:
        text += page.get_text()

    return text


def ask_groq(prompt, max_tokens=200):
    """
    Send a prompt to the Groq API and return the response.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",  # or another Groq model
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=max_tokens
    )

    return response.choices[0].message.content