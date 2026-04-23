import importlib.util
import os
import sys


CONVERT_TO_MARKDOWN = """

Texte :
{text}

Markdown :
"""


def validate_prompt_exists(prompt_name: str) -> str:
    if prompt_name is None:
        print("Entrez votre prompt (terminez avec Ctrl+D) :")
        prompt = sys.stdin.read().strip()
        prompt = prompt + "\n\nTexte :\n{text}"
        return prompt

    prompts_path = os.path.join(os.path.dirname(__file__), "templates_prompts.py")

    if os.path.exists(prompts_path):
        try:
            spec = importlib.util.spec_from_file_location("templates_prompts", prompts_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            if hasattr(module, prompt_name):
                prompt = getattr(module, prompt_name)
                if "{text}" not in prompt:
                    raise ValueError(f"Le prompt '{prompt_name}' doit contenir {{text}}")
                return prompt
        except ValueError:
            raise
        except Exception as e:
            print(f"Warning: could not load templates_prompts.py: {e}")

    print(f"Warning: prompt '{prompt_name}' not found, enter your prompt (Ctrl+D to finish):")
    prompt = sys.stdin.read().strip()
    if "{text}" not in prompt:
        raise ValueError("Le prompt doit contenir {text}")
    return prompt
