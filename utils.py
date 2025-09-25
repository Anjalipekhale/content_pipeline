
import google.generativeai as genai
import concurrent.futures
from typing import List
import streamlit as st  # Add this import

# Initialize Gemini API
genai.configure(api_key="AIzaSyCUi9pQ8KgnGJFjpRxuRdJJp7LITh78K_I")

# Cache the model instance
@st.cache_resource
def get_model():
    return genai.GenerativeModel(model_name="gemini-1.5-flash")

# Single content generation
def generate_content(prompt: str) -> str:
    try:
        model = get_model()
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error generating content: {e}"

# Parallel content generation for multiple platforms
def generate_content_parallel(prompts: List[str]) -> List[str]:
    """
    Generate content for multiple prompts in parallel using thread pool
    """
    def generate_single(prompt):
        try:
            model = get_model()
            response = model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            return f"Error: {str(e)}"
    
    # Use thread pool for parallel execution
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(generate_single, prompts))
    
    return results

# Sentiment analysis (simplified)
def analyze_sentiment(text: str) -> str:
    # Use a simpler, faster approach for sentiment
    prompt = f"Analyze sentiment of this text. Return ONLY one word: Positive, Neutral, or Negative:\n\n{text[:500]}"  # Limit text length for speed
    return generate_content(prompt) 