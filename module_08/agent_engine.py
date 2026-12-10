"""Download, manage, and run local GGUF models for the research agents."""

import json
import os
from pathlib import Path, PurePosixPath

MODELS_DIR = Path(__file__).resolve().parent / "models"
DEFAULT_MODEL_REPO = "Qwen/Qwen3-8B-GGUF"
DEFAULT_MODEL_FILE = "Qwen3-8B-Q4_K_M.gguf"
DEFAULT_MODEL_PATH = MODELS_DIR / DEFAULT_MODEL_FILE

CONTEXT_TOKENS = 4096
DEFAULT_TEMPERATURE = 0.2
DEFAULT_TOP_P = 0.9
DEFAULT_MAX_TOKENS = 700
MAX_SEARCHES = 2

SEARCH_TOOL = [
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the live web and return text snippets with source URLs.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Short search keywords.",
                    }
                },
                "required": ["query"],
            },
        },
    }
]

RESEARCHER_SYSTEM = """You are the Web Researcher Agent.
You do not know current facts. Use the search_web tool before you write notes.
To search, reply with only this JSON object and no other text:
{"tool": "search_web", "query": "short keywords"}
You may search up to two times.
After the tool results arrive, stop searching and reply in this form:
NOTES:
- fact one (source url)
- fact two (source url)
SOURCES:
- url
Do not write the final report."""

WRITER_SYSTEM = """You are the Report Writer Agent.
Turn the researcher's notes into a polished markdown report.
Use this shape:
# Title
## Summary
## Findings
## Sources
List only URLs that appear in the notes. Do not invent sources or numbers.
If the notes are thin, say what is uncertain."""


def default_model_path():
    """Return CIT95_MODEL_PATH or the default local Qwen model path."""
    configured = os.environ.get("CIT95_MODEL_PATH", "").strip()
    return Path(configured).expanduser() if configured else DEFAULT_MODEL_PATH


def list_local_models():
    """List GGUF files downloaded under the project's models directory."""
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    return sorted(path.resolve() for path in MODELS_DIR.rglob("*.gguf") if path.is_file())


def list_hugging_face_gguf_files(repo_id):
    """Return GGUF filenames in a public or locally authenticated Hub repo."""
    repo_id = (repo_id or "").strip()
    if not repo_id or repo_id.startswith("hf.co/"):
        raise ValueError("Enter a Hugging Face repository ID such as owner/model-name.")
    from huggingface_hub import HfApi

    return sorted(
        filename
        for filename in HfApi().list_repo_files(repo_id=repo_id)
        if filename.lower().endswith(".gguf")
    )


def download_gguf_model(repo_id, filename):
    """Download one GGUF file into the project models directory."""
    repo_id = (repo_id or "").strip()
    filename = (filename or "").strip()
    relative_path = PurePosixPath(filename)
    if not repo_id or repo_id.startswith("hf.co/"):
        raise ValueError("Enter a Hugging Face repository ID such as owner/model-name.")
    if (
        not filename
        or not filename.lower().endswith(".gguf")
        or relative_path.is_absolute()
        or ".." in relative_path.parts
    ):
        raise ValueError("Choose a valid .gguf filename from the repository.")

    from huggingface_hub import hf_hub_download

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    local_path = Path(
        hf_hub_download(
            repo_id=repo_id,
            filename=filename,
            local_dir=MODELS_DIR,
        )
    ).resolve()
    if not local_path.is_relative_to(MODELS_DIR.resolve()):
        raise ValueError("The downloaded file path is outside the project's models folder.")
    return local_path


def format_file_size(path):
    """Format a file size using familiar binary units."""
    size = Path(path).stat().st_size
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024 or unit == "TB":
            return f"{size:.1f} {unit}" if unit != "B" else f"{size} B"
        size /= 1024


def parse_search_call(text):
    """Read a search_web query from a JSON tool call in model text."""
    if not text:
        return None
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end <= start:
        return None
    try:
        payload = json.loads(text[start:end + 1])
    except json.JSONDecodeError:
        return None
    if not isinstance(payload, dict):
        return None
    tool_name = payload.get("tool") or payload.get("name")
    query = payload.get("query", "")
    if tool_name == "search_web" and str(query).strip():
        return str(query).strip()
    return None


def _query_from_message(message):
    """Prefer a native tool call, then a JSON tool call in the text."""
    for call in message.get("tool_calls") or []:
        function = call.get("function") or {}
        if function.get("name") != "search_web":
            continue
        arguments = function.get("arguments") or "{}"
        if isinstance(arguments, str):
            try:
                arguments = json.loads(arguments)
            except json.JSONDecodeError:
                arguments = {}
        if not isinstance(arguments, dict):
            continue
        query = str(arguments.get("query", "")).strip()
        if query:
            return query
    return parse_search_call(message.get("content") or "")


class AgentEngine:
    """Two-agent loop using a local GGUF model through llama.cpp."""

    def __init__(self, model_path, n_ctx=CONTEXT_TOKENS):
        self.model_path = Path(model_path).expanduser().resolve()
        if not self.model_path.is_file() or self.model_path.suffix.lower() != ".gguf":
            raise FileNotFoundError(f"GGUF model file not found: {self.model_path}")

        from llama_cpp import Llama

        self.llm = Llama(
            model_path=str(self.model_path),
            n_ctx=n_ctx,
            n_gpu_layers=0,
            verbose=False,
        )

    def run(self, user_query, temperature=DEFAULT_TEMPERATURE, top_p=DEFAULT_TOP_P,
            max_tokens=DEFAULT_MAX_TOKENS, on_status=None):
        """Pass the question from the researcher to the writer and return the report."""
        notes = self._research(user_query, temperature, top_p, max_tokens, on_status)
        self._status(on_status, "Writer is writing the report...")
        report = self._complete(
            [
                {"role": "system", "content": WRITER_SYSTEM},
                {
                    "role": "user",
                    "content": "User question: " + user_query + "\n\nResearch notes:\n" + notes,
                },
            ],
            temperature,
            top_p,
            max_tokens,
            use_tools=False,
        )
        return report.strip() or "The writer did not return a report."

    def _research(self, user_query, temperature, top_p, max_tokens, on_status):
        messages = [
            {"role": "system", "content": RESEARCHER_SYSTEM},
            {"role": "user", "content": user_query},
        ]
        searches_used = 0

        while searches_used < MAX_SEARCHES:
            self._status(on_status, "Researcher is choosing a search...")
            message = self._complete(
                messages, temperature, top_p, max_tokens, use_tools=True, raw=True
            )
            content = (message.get("content") or "").strip()
            query = _query_from_message(message)
            if query is None:
                if searches_used == 0:
                    query = user_query
                else:
                    return content or "The researcher did not return notes."

            searches_used += 1
            self._status(on_status, "Researcher is searching the web...")
            from tools import search_web

            results = search_web(query)
            messages.append({"role": "assistant", "content": content or query})
            follow_up = "search_web results for \"" + query + "\":\n" + results
            if searches_used < MAX_SEARCHES:
                follow_up += (
                    "\n\nNeed another search? Reply with only the JSON tool call. "
                    "Otherwise reply with NOTES and SOURCES."
                )
            else:
                follow_up += "\n\nDo not search again. Reply with NOTES and SOURCES."
            messages.append({"role": "user", "content": follow_up})

        self._status(on_status, "Researcher is compiling notes...")
        notes = self._complete(
            messages, temperature, top_p, max_tokens, use_tools=False
        )
        return notes.strip() or "The researcher did not return notes."

    def _complete(self, messages, temperature, top_p, max_tokens, use_tools, raw=False):
        request = {
            "messages": messages,
            "temperature": float(temperature),
            "top_p": float(top_p),
            "max_tokens": int(max_tokens),
        }
        if use_tools:
            request["tools"] = SEARCH_TOOL
            request["tool_choice"] = "auto"

        try:
            response = self.llm.create_chat_completion(**request)
        except Exception:
            if not use_tools:
                raise
            request.pop("tools", None)
            request.pop("tool_choice", None)
            response = self.llm.create_chat_completion(**request)

        message = response["choices"][0]["message"]
        return message if raw else (message.get("content") or "")

    def _status(self, on_status, text):
        if on_status is not None:
            on_status(text)
