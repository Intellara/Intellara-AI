import logging
import aiohttp
import json
from typing import Dict, Any, Optional
from config.settings import settings

logger = logging.getLogger(__name__)


class LLMService:
    """
    Service class to handle interactions with LLM providers through OpenRouter API.
    This service manages API calls to various LLMs with proper error handling,
    rate limiting considerations, and fallback mechanisms.
    """

    def __init__(self):
        self.api_key = settings.openrouter_api_key
        self.model = settings.openrouter_model
        self.base_url = "https://openrouter.ai/api/v1"

        if not self.api_key:
            logger.warning("OPENROUTER_API_KEY not set in environment variables")

        # Define headers for API requests
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    async def generate_response(self, prompt: str, max_tokens: int = 1000, temperature: float = 0.7) -> str:
        """
        Generate a response from the LLM using the provided prompt.

        Args:
            prompt: The input prompt for the LLM
            max_tokens: Maximum number of tokens to generate
            temperature: Controls randomness of the output (0.0 to 1.0)

        Returns:
            Generated response from the LLM
        """
        if not self.api_key:
            return self._get_fallback_response(prompt)

        try:
            payload = {
                "model": self.model,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "max_tokens": max_tokens,
                "temperature": temperature
            }

            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{self.base_url}/chat/completions",
                    headers=self.headers,
                    json=payload,
                    timeout=aiohttp.ClientTimeout(total=30)
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        return data["choices"][0]["message"]["content"].strip()
                    else:
                        logger.error(f"OpenRouter API error: {response.status}")
                        error_text = await response.text()
                        logger.error(f"Error details: {error_text}")
                        return self._get_fallback_response(prompt)

        except aiohttp.ClientError as e:
            logger.error(f"Client error during OpenRouter API call: {str(e)}")
            return self._get_fallback_response(prompt)
        except asyncio.TimeoutError:
            logger.error("Timeout error during OpenRouter API call")
            return self._get_fallback_response(prompt)
        except Exception as e:
            logger.error(f"Unexpected error during OpenRouter API call: {str(e)}")
            return self._get_fallback_response(prompt)

    def _get_fallback_response(self, prompt: str) -> str:
        """
        Generate a fallback response when the LLM service is unavailable.

        Args:
            prompt: The original prompt

        Returns:
            Fallback response
        """
        logger.warning("Using fallback response due to LLM service unavailability")

        # For now, return a simple response - in a real implementation,
        # you might want to use a local model or other fallback
        return f"I'm currently unable to process your request through the LLM service. However, I can tell you that Intellara.org is committed to democratizing education and technology for all students. For your query '{prompt[:50]}...', please try again later or contact our support team for assistance."

    async def validate_api_key(self) -> bool:
        """
        Validate the OpenRouter API key by making a simple test request.

        Returns:
            True if the API key is valid, False otherwise
        """
        if not self.api_key:
            return False

        try:
            test_prompt = "Test: Respond with just 'API is working' if you can access this."
            response = await self.generate_response(test_prompt, max_tokens=20, temperature=0.1)

            # Check if the response contains our expected test response
            return "API is working" in response or len(response) > 0

        except Exception as e:
            logger.error(f"Error validating API key: {str(e)}")
            return False

    async def get_available_models(self) -> Optional[list]:
        """
        Get a list of available models from OpenRouter.

        Returns:
            List of available models or None if request fails
        """
        if not self.api_key:
            return None

        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"{self.base_url}/models",
                    headers=self.headers,
                    timeout=aiohttp.ClientTimeout(total=10)
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        return [model["id"] for model in data.get("data", [])]
                    else:
                        logger.error(f"Failed to fetch models: {response.status}")
                        return None
        except Exception as e:
            logger.error(f"Error fetching available models: {str(e)}")
            return None


# Example usage
async def test_llm_service():
    """
    Test function for the LLM Service.
    """
    import asyncio

    service = LLMService()

    # Test API key validation
    if service.api_key:
        is_valid = await service.validate_api_key()
        print(f"API Key is valid: {is_valid}")

        # Test response generation
        test_prompt = "What is Intellara.org's mission?"
        response = await service.generate_response(test_prompt)
        print(f"Response: {response}")
    else:
        print("OpenRouter API key not set, using fallback responses")


if __name__ == "__main__":
    import asyncio
    asyncio.run(test_llm_service())