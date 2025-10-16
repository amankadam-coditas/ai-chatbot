from src.ai_chatbot.core.config import (
    API_KEY,
    API_BASE_URL,
    LLM_NAME,
    EMPLOYEE_DATA_FILE_ADDRESS,
)
from src.ai_chatbot.prompt_templates import PromptTemplate
from src.ai_chatbot.utils.util import read_csv, get_file_path
import openai

csv_file_path = get_file_path(file_address=EMPLOYEE_DATA_FILE_ADDRESS)
CSV_DATA_MODEL = read_csv(csv_file_path)


def main():
    client = openai.OpenAI(
        api_key=API_KEY,
        base_url=API_BASE_URL,
    )
    system_prompt = PromptTemplate.FEW_SHOT_PROMPT.value.format(CSV_DATA=CSV_DATA_MODEL)
    chat_logs = [
        {
            "role": "system",
            "content": system_prompt,
        }
    ]

    def confirm():
        result = False
        confirmation = input("Are you sure you want to quit.? [Y/N] ")
        if confirmation.lower() == "y":
            result = True
        return result

    def invoke_llm(user_input: str):
        user_input = {"role": "user", "content": user_input}
        chat_logs.append(user_input)
        completion = client.chat.completions.create(
            model=LLM_NAME,
            messages=chat_logs,
            temperature=1,
            top_p=1,
            max_tokens=4096,
        )

        assistant_response = completion.choices[0].message.content
        chatbot_response = {
            "role": "assistant",
            "content": assistant_response,
        }
        chat_logs.append(chatbot_response)
        return assistant_response

    while True:
        try:
            user_prompt = input("[USER] : ")
            if user_prompt.lower() == "quit":
                raise KeyboardInterrupt

            assistant_response = invoke_llm(user_prompt)
            print(f"\n[ASSISTANT] : {assistant_response}\n")
        except KeyboardInterrupt:
            if confirm():
                break
            else:
                continue
        except Exception:
            print("Some occured.")
            continue


if __name__ == "__main__":
    main()
