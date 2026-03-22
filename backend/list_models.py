#!/usr/bin/env python3
"""
List available Gemini models
"""
import google.generativeai as genai

# Configure API
api_key = "AIzaSyD72lTg4YvNFO5g5j8G3zL7nDqcMcGvPv0"
genai.configure(api_key=api_key)

# List all available models
print("=== Available Gemini Models ===\n")
for model in genai.list_models():
    print(f"Model: {model.name}")
    print(f"Display Name: {model.display_name}")
    print(f"Description: {model.description}")
    print(f"Input Token Limit: {model.input_token_limit}")
    print(f"Output Token Limit: {model.output_token_limit}")
    print(f"Supported Methods: {model.supported_generation_methods}")
    print("-" * 50)
