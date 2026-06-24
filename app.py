import os
from dotenv import load_dotenv
import google.generativeai as genai

from tools.calculator import calculate
from tools.search import search_web
from vector_db.chroma_store import search_chunks

from agents.tool_selector import choose_tool
from agents.planner import create_plan

# ==========================
# Load Environment Variables
# ==========================

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ==========================
# Gemini Model
# ==========================

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

chat = model.start_chat(history=[])

# ==========================
# Start Assistant
# ==========================

print("=" * 50)
print("AI Research Assistant Started!")
print("Type 'exit' to quit.")
print("=" * 50)

# ==========================
# Main Loop
# ==========================

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("\nGoodbye!")
        break

    try:

        # ==========================
        # Tool Selection
        # ==========================

        tool = choose_tool(model, user_input)

        print(f"\n[Selected Tool: {tool}]")

        # ==========================
        # Calculator
        # ==========================

        if tool == "calculator":

            result = calculate(user_input)

            prompt = f"""
            User Question:
            {user_input}

            Calculator Result:
            {result}

            Explain naturally.
            """

            response = chat.send_message(prompt)

            print("\nAI:", response.text)

        # ==========================
        # Search
        # ==========================

        elif tool == "search":

            result = search_web(user_input)

            prompt = f"""
            Search Result:
            {result}

            User Question:
            {user_input}

            Answer clearly.
            """

            response = chat.send_message(prompt)

            print("\nAI:", response.text)

        # ==========================
        # RAG
        # ==========================

        elif tool == "rag":

            chunks = search_chunks(user_input)

            context = "\n\n".join(chunks)

            prompt = f"""
            Answer ONLY using the context below.

            Context:
            {context}

            Question:
            {user_input}
            """

            response = chat.send_message(prompt)

            print("\nAI:", response.text)

        # ==========================
        # Planner
        # ==========================

        elif tool == "planner":

            plan = create_plan(
                model,
                user_input
            )

            print("\n=== PLAN ===")
            print(plan)

        # ==========================
        # Chat
        # ==========================

        else:

            response = chat.send_message(
                user_input
            )

            print("\nAI:", response.text)

    except Exception as e:

        print("\nError:", e)