import fitz
import os
from dotenv import load_dotenv
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")
google_api_key = os.getenv("GOOGLE_API_KEY")
from langchain_groq import ChatGroq
from langchain_google_genai.embeddings import GoogleGenerativeAIEmbeddings

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    google_api_key=google_api_key
)

llm = ChatGroq(
    temperature=0.7,
    model_name="llama-3.1-8b-instant",
    api_key=groq_api_key
)


def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from a PDF file.
    
    Args:
        uploaded_file (file-like): The PDF file.
        
    Returns:
        str: Extracted text.
    """
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text


def ask_groq(prompt, max_tokens=500):
    """
    Sends a prompt to the Groq LLM and returns the response.

    Args:
        prompt (str): User prompt.
        max_tokens (int): Max output tokens.

    Returns:
        str: Groq LLM response.
    """
    response = llm.invoke(prompt)
    return response
