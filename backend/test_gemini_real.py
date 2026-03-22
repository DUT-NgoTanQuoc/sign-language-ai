#!/usr/bin/env python3
"""
Interactive test for Gemini AI service with real API
"""
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.dirname(__file__))

from app.services.gemini_service import GeminiService

def main():
    # Initialize service with API key
    api_key = "AIzaSyD72lTg4YvNFO5g5j8G3zL7nDqcMcGvPv0"
    service = GeminiService(api_key=api_key)
    
    print("=== Test Gemini AI - Nhập từ khóa để tạo câu ===")
    print("Nhập các từ khóa cách nhau bằng dấu cách (hoặc 'quit' để thoát):")
    print("Ví dụ: xin chao")
    print("Ví dụ: cam on ban")
    print("Ví dụ: hom nay thoi tiet dep")
    print()
    
    while True:
        try:
            keywords_input = input("Từ khóa: ").strip()
            
            if keywords_input.lower() == 'quit':
                print("Tạm biệt!")
                break
            
            if not keywords_input:
                continue
            
            # Parse keywords
            keywords = keywords_input.split()
            print(f"Đang xử lý: {keywords}")
            
            # Get AI response
            sentence = service.generate_sentence(keywords)
            print(f"AI tạo câu: {sentence}")
            print("-" * 50)
            
        except Exception as e:
            print(f"Lỗi: {e}")
            print("-" * 50)

if __name__ == "__main__":
    main()
