import asyncio
import os
from app.services.gemini_service import GeminiService

# Set the API key for testing (will use mock if invalid)
os.environ["GEMINI_API_KEY"] = "AIzaSyD72lTg4YvNFO5g5j8G3zL7nDqcMcGvPv0"

async def interactive_test():
    service = GeminiService()

    print("=== Test Gemini AI - Nhập từ khóa để tạo câu ===")
    print("Nhập các từ khóa cách nhau bằng dấu cách (hoặc 'quit' để thoát):")
    print("Ví dụ: xin chao")
    print("Ví dụ: cam on ban")
    print()

    while True:
        try:
            user_input = input("Từ khóa: ").strip()

            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Tạm biệt!")
                break

            if not user_input:
                print("Vui lòng nhập từ khóa.")
                continue

            keywords = user_input.split()
            print(f"Đang xử lý: {keywords}")

            result = await service.generate_text(keywords)
            print(f"AI tạo câu: {result}")
            print("-" * 50)

        except KeyboardInterrupt:
            print("\nTạm biệt!")
            break
        except Exception as e:
            print(f"Lỗi: {e}")

if __name__ == "__main__":
    asyncio.run(interactive_test())