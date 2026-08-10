import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# -------------------------
# 1. Our actual Python tool
# -------------------------

def calculate(expression):
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)

    except Exception as e:
        return f"Error: {str(e)}"


# -------------------------
# 2. Tell Groq about the tool
# -------------------------

tools = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Calculate a mathematical expression.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The mathematical expression to calculate."
                    }
                },
                "required": ["expression"]
            }
        }
    }
]


# -------------------------
# 3. User request
# -------------------------

messages = [
    {
        "role": "system",
        "content": """
        You are a helpful AI agent.

        You have access to a calculator tool.

        Use the calculator whenever the user asks
        for a mathematical calculation.
        """
    },
    {
        "role": "user",
        "content": "What is 25 * 48?"
    }
]


# -------------------------
# 4. Ask Groq what to do
# -------------------------

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)


message = response.choices[0].message


# -------------------------
# 5. Did the AI request a tool?
# -------------------------

if message.tool_calls:

    for tool_call in message.tool_calls:

        tool_name = tool_call.function.name

        arguments = json.loads(
            tool_call.function.arguments
        )

        print("AI requested tool:", tool_name)
        print("Arguments:", arguments)

        # -------------------------
        # 6. Execute the tool
        # -------------------------

        if tool_name == "calculate":

            result = calculate(
                arguments["expression"]
            )

        else:

            result = "Unknown tool"


        print("Tool result:", result)


        # -------------------------
        # 7. Send result back to AI
        # -------------------------

        messages.append(message)

        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result
            }
        )


        # -------------------------
        # 8. Let AI produce final answer
        # -------------------------

        final_response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            tools=tools
        )

        print(
            "\nAgent:",
            final_response.choices[0].message.content
        )

else:

    print(
        "Agent:",
        message.content
    )