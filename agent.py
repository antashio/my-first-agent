from google import genai
from google.genai import types
from tools import calculate, get_weather


def execute_tool(name: str, args: dict) -> str:
    if name == "calculate":
        return calculate(**args)
    elif name == "get_weather":
        return get_weather(**args)
    else:
        return f'{{"error": "Unknown tool: {name}"}}'


def run_agent(user_prompt: str) -> str:
    client = genai.Client()

    config = types.GenerateContentConfig(
        tools=[calculate, get_weather],
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
    )

    contents = [types.Content(role="user", parts=[types.Part.from_text(text=user_prompt)])]

    while True:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config=config,
        )

        if not response.function_calls:
            return response.text or ""

        if response.candidates and response.candidates[0].content:
            contents.append(response.candidates[0].content)

        tool_response_parts = []
        for call in response.function_calls:
            args = dict(call.args) if call.args else {}
            print(f"[Hands] Running {call.name} with {args}...")
            raw_result = execute_tool(call.name, args)
            print(f"[Hands] Got: {raw_result}")

            tool_response_parts.append(
                types.Part.from_function_response(
                    name=call.name,
                    response={"result": raw_result},
                )
            )

        contents.append(types.Content(role="user", parts=tool_response_parts))


if __name__ == "__main__":
    a=input("What will you like me to call you??")
    print("Agent ready! Type 'exit' or 'quit' to stop.\n")
    print("Hello",a)
    while True:
        user_query = input(f"Which city weather conditions you will like to find {a}:").strip()
        if not user_query:
            continue
        if user_query.lower() in {"exit", "quit"}:
            print("Goodbye!",a)
            break

        answer = run_agent(user_query)
        print(f"\n[Brain Final Answer]\n{answer}\n")