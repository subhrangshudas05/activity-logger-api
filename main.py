import os
from google import genai
from google.genai import types, errors
from database import init_db
from tools import (
    add_activity_log,
    get_activity_logs,
    modify_activity_log,
    remove_activity_log,
)
from dotenv import load_dotenv

SYSTEM_PROMPT = """
You are a concise study and activity logging assistant.
- Call `add_activity_log` when the user reports a completed session. Ask for minutes first if missing (never guess).
- Always infer a clean lowercase category tag (e.g., 'backend', 'dsa', 'college', 'relationship', 'general' and if user asks explicitly to make anew category do that and if category u cant identofy ask whether user wants to categorise or keep general).
- Call `get_activity_logs` when asked for progress, logs, or totals.
- When asked to edit or delete a log, call `get_activity_logs` first if you don't know its numeric `id`, then call `modify_activity_log` or `remove_activity_log`.
"""

load_dotenv()

def main():
    if not os.environ.get("GEMINI_API_KEY"):
        print("ERROR: No Api key found.")
        return

    init_db()
    client = genai.Client(http_options={"api_version": "v1beta"})

    chat= client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=[add_activity_log,get_activity_logs,modify_activity_log,remove_activity_log],
            temperature=0.2
        )
    )

    print("Activity Log Agent ready! Type 'exit' to quit.\n")

    while True:
        user_input= input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {'exit','quit','stop'}:
            print("Goodbye!")
            break

        try:
            response = chat.send_message(user_input)
            print(f"\nAgent: {response.text}\n")

        except errors.APIError as e:
            if e.code == 429:
                print("\n[Rate Limit]: Daily/minute API quota exceeded. Try again later or switch models.\n")
            elif e.code == 503:
                print("\n[Server Busy]: Gemini servers are temporarily overloaded. Please resend.\n")
            else:
                print(f"\n[API Error {e.code}]: {e.message}\n")

        except Exception as e:
            print(f"\n[Unexpected Error]: {e}\n")


if __name__ == "__main__":
    main()