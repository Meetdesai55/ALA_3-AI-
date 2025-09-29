import os
import google.generativeai as genai  # ✅ correct import

# Get API key from env variable or hardcode (not recommended for production)
api_key = os.getenv("GEMINI_API_KEY") or "AIzaSyCkU3txza6zuvePfBZBdRd2nJlNTYjAaEs"

if not api_key:
    raise ValueError("Missing GEMINI_API_KEY. Set it in your environment first.")

# Configure client
genai.configure(api_key=api_key)

# Initialize the model
model = genai.GenerativeModel("gemini-2.5-flash")  # ✅ use correct model name

print("Chatbot is ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Chatbot: Goodbye!")
        break

    # Generate response
    response = model.generate_content(user_input)

    print("Chatbot:", response.text)