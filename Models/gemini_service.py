
import os
from google import genai
from dotenv import load_dotenv
import logging
import json

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

class GeminiService:
    """
    Service for interacting with Google's Gemini API.
    Handles model initialization and response generation.
    """
    
    def __init__(self):
        """Initialize Gemini API client."""
        api_key = os.getenv("Google_API")
        if not api_key:
            logger.error("Google_API key not found in environment variables")
            self.client = None
        else:
            # Set the API key as environment variable for the SDK
            os.environ["GEMINI_API_KEY"] = api_key
            self.client = genai.Client()
            logger.info("Gemini API configured successfully with gemini-2.5-flash")

    def generate_response(self, prompt: str) -> str:
        """
        Generate a response from the Gemini model.
        
        Args:
            prompt: The prompt to send to the model.
            
        Returns:
            The generated text response.
        """
        if not self.client:
            logger.error("Gemini client not initialized")
            return ""
            
        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            return response.text
        except Exception as e:
            logger.error(f"Error generating content with Gemini: {e}")
            return ""

    def generate_json_response(self, prompt: str) -> str:
        """
        Generate a JSON response. 
        Prompts the model to output JSON and cleans up the response.
        """
        if not self.client:
            logger.error("Gemini client not initialized")
            return "{}"
            
        json_prompt = f"{prompt}\n\nIMPORTANT: Respond with valid JSON only. Do not use markdown code blocks or extra text."
        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=json_prompt
            )
            text = response.text
            # Basic cleanup if the model includes markdown
            text = text.replace("```json", "").replace("```", "").strip()
            return text
        except Exception as e:
            logger.error(f"Error generating JSON content with Gemini: {e}")
            return "{}"
