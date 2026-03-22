import asyncio
import os
from app.services.gemini_service import GeminiService

# Set the API key for testing
os.environ["GEMINI_API_KEY"] = "AIzaSyD72lTg4YvNFO5g5j8G3zL7nDqcMcGvPv0"

async def test_gemini():
    service = GeminiService()

    # Test cases
    test_keywords = [
        ["xin", "chao"],
        ["cam", "on", "ban"],
        ["to", "muon", "di", "nha", "ve", "sinh"],
        ["hom", "nay", "thoi", "tiet", "dep"],
        ["ban", "co", "the", "giup", "to"]
    ]

    print("Testing Gemini API with manual keyword inputs:")
    print("=" * 50)

    for i, keywords in enumerate(test_keywords, 1):
        print(f"\nTest {i}: Keywords = {keywords}")
        try:
            result = await service.generate_text(keywords)
            print(f"Generated sentence: {result}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_gemini())