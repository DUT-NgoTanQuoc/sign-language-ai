import google.generativeai as genai
from app.core.config import settings
from app.core.logger import logger

class GeminiService:
    def __init__(self, api_key=None):
        # Check if API key is provided or use from settings
        api_key_to_use = api_key or settings.gemini_api_key
        
        if api_key_to_use and api_key_to_use != "your_gemini_api_key_here":
            try:
                genai.configure(api_key=api_key_to_use)
                self.model = "gemini-2.5-flash"
                self.use_mock = False
                logger.info("Gemini API initialized successfully")
            except Exception as e:
                logger.warning(f"Failed to initialize Gemini API: {e}. Using mock responses.")
                self.use_mock = True
        else:
            logger.info("Using mock Gemini responses (no valid API key)")
            self.use_mock = True

    def generate_sentence(self, keywords):
        """Generate natural language sentence from keywords"""
        try:
            if not keywords or len(keywords) == 0:
                return "Không có từ khóa để xử lý"

            # Join keywords for prompt
            keyword_text = " ".join(keywords)

            if self.use_mock:
                # Mock responses for testing
                mock_responses = {
                    "xin chao": "Xin chào bạn!",
                    "cam on ban": "Cảm ơn bạn rất nhiều!",
                    "to muon di nha ve sinh": "Xin lỗi, cho tôi hỏi nhà vệ sinh ở đâu vậy?",
                    "hom nay thoi tiet dep": "Hôm nay thời tiết đẹp quá!",
                    "ban co the giup to": "Bạn có thể giúp tôi được không?"
                }

                # Find closest match or create a generic response
                for key, response in mock_responses.items():
                    if all(word in keyword_text for word in key.split()):
                        return response

                # Generic response
                return f"Tôi hiểu bạn muốn nói: {' '.join(keywords)}"

            # Create prompt for Vietnamese natural language generation
            prompt = f"""
Bạn là một trợ lý phiên dịch ngôn ngữ ký hiệu. Dựa vào các từ khóa rời rạc người dùng cung cấp,
hãy viết lại thành một câu giao tiếp tiếng Việt hoàn chỉnh, tự nhiên và lịch sự nhất.

Từ khóa: {keyword_text}

Yêu cầu:
- Tạo một câu hoàn chỉnh, tự nhiên
- Sử dụng ngôn ngữ lịch sự, thân thiện
- Nếu có thể, suy luận ngữ cảnh để tạo câu có ý nghĩa
- Nếu không đủ thông tin, tạo câu hỏi phù hợp

Ví dụ:
- Từ khóa: "me want bathroom where" -> "Xin lỗi, cho tôi hỏi nhà vệ sinh ở đâu vậy?"
- Từ khóa: "hello thank_you" -> "Xin chào, cảm ơn bạn!"
- Từ khóa: "please help me" -> "Xin vui lòng giúp tôi với!"

Câu trả lời chỉ bao gồm câu tiếng Việt, không giải thích thêm.
"""

            # Generate response
            model = genai.GenerativeModel(self.model)
            response = model.generate_content(prompt)

            if response and response.text:
                generated_text = response.text.strip()
                logger.info(f"Gemini generated: {generated_text}")
                return generated_text
            else:
                logger.warning("Gemini returned empty response")
                return "Không thể tạo câu từ từ khóa"

        except Exception as e:
            logger.error(f"Gemini API error: {e}")
            return f"Lỗi xử lý AI: {e}"

    async def generate_text(self, keywords):
        """Async wrapper for generate_sentence"""
        return self.generate_sentence(keywords)