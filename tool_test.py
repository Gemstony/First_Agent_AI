def calculate(expression):
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)

    except Exception as e:
        return f"Error: {str(e)}"


answer = calculate("25 * 48")

print(answer)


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
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Find the current weather based on the city",
            "parameters":{
                "type": "object",
                "properties": {
                    "city": {
                        "type": "String",
                        "description": "Name of the city"
                    }
                },
                "required": ["city"]
            }
        }

    },
    {
        "type": "function",
        "function": {
            "name": "send_email",
            "description": "Used to send an email to the specified user",
            "parameters": {
                "type": "object",
                "properties":{
                    "email":{
                        "type": "String",
                        "description": "email supposed to receive the message"
                    },
                    "title":{
                        "type": "String",
                        "description": "Title of the email"
                    },
                     "body":{
                        "type": "string",
                        "description": "Body of the email"
                    }
                },
                "required": ["email", "title", "body"]
            }
        }
    }
]

def send_email(email, title, body):
    try:
        print("Email sent successfully")
        return "success"

    except Exception as e:
        return f'Error: {str(e)}'