# BetterDoc

Command-line tool that processes text files using Claude AI via LangChain. Apply prompt templates to transform documents — convert to Markdown, summarize, extract structured data, or run any custom prompt.

## Requirements

- Python 3.9+
- An Anthropic API key

## Installation

```bash
git clone <repo-url>
cd BetterDoc
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file at the root with your API key:

```
ANTHROPIC_API_KEY=your_api_key_here
```

## Usage

```bash
python3 main.py <input_file> <output_dir> <output_name> [prompt_name]
```

| Argument | Description |
|---|---|
| `input_file` | Path to the input text file |
| `output_dir` | Directory where the output file will be saved (created if it does not exist) |
| `output_name` | Name of the output file (e.g. `result.md`) |
| `prompt_name` | Optional. Name of a prompt defined in `templates_prompts.py` |

If `prompt_name` is omitted or not found in `templates_prompts.py`, the program prompts you to enter a custom prompt interactively (end input with `Ctrl+D`). Custom prompts must include `{text}` as a placeholder for the input content.

## Examples

Convert a document to Markdown using the built-in template:

```bash
python3 main.py doc.txt output/ result.md CONVERT_TO_MARKDOWN
```

Summarize a document:

```bash
python3 main.py doc.txt output/ summary.md SUMMARIZE
```

Extract structured data as JSON:

```bash
python3 main.py doc.txt output/ data.md EXTRACT_JSON
```

Run with a custom prompt entered interactively:

```bash
python3 main.py doc.txt output/ result.md
```

## Prompt templates

Prompts are defined as string variables in `templates_prompts.py`. Each prompt must include `{text}` as a placeholder.

```python
MY_PROMPT = """
Your instructions here.

Texte :
{text}

Result :
"""
```

Pass the variable name as the fourth argument to use it.

## Project structure

```
BetterDoc/
├── main.py               # Entry point
├── errors.py             # Input/output validation
├── utils.py              # Prompt loading logic
├── templates_prompts.py  # Prompt template definitions
├── requirements.txt      # Python dependencies
└── .env                  # API key (not committed)
```
