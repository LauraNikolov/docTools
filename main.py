import os
import sys
from utils import validate_prompt_exists
from errors import validate_input, validate_output
from langchain_anthropic import ChatAnthropic
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv


def load_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def apply_prompt(prompt_template: str, text: str) -> str:
    llm = ChatAnthropic(model="claude-sonnet-4-6")
    prompt = PromptTemplate.from_template(prompt_template)
    chain = prompt | llm
    response = chain.invoke({"text": text})
    return response.content


def save_markdown(content, output_path):
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"File saved: {output_path}")


def arg_is_valid(input_path: str, output_dir: str, output_name: str):
    validate_input(input_path)
    validate_output(output_dir, output_name)


if __name__ == "__main__":
    load_dotenv()

    if len(sys.argv) < 4 or len(sys.argv) > 5:
        print("Usage: python3 main.py <input> <output_dir> <output_name> [prompt]")
        sys.exit(1)

    input_path: str = sys.argv[1]
    output_dir: str = sys.argv[2]
    output_name: str = sys.argv[3]
    prompt_name: str = sys.argv[4] if len(sys.argv) == 5 else None

    if os.sep in output_name or (os.altsep and os.altsep in output_name):
        print(f"Error: output_name must not contain path separators: {output_name}")
        sys.exit(1)

    try:
        prompts = validate_prompt_exists(prompt_name)
        arg_is_valid(input_path, output_dir, output_name)
        text = load_txt(input_path)
        if not text.strip():
            raise ValueError("Input file is empty")
        content = apply_prompt(prompts, text)
        save_markdown(content, os.path.join(output_dir, output_name))

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
