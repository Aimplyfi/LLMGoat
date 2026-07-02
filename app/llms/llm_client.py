"""Shared LLM backend for all LLMGoat challenges.

Backend selection is automatic:

* If ``ANTHROPIC_API_KEY`` is set (e.g. in a ``.env`` file), responses are
  streamed from Claude via the official Anthropic SDK.
* Otherwise the original Ollama ``/api/generate`` endpoint is used, preserving
  the previous behaviour with no configuration changes.

Every challenge module calls :func:`stream_generate`, so switching backends is a
single environment-variable change and requires no edits to the challenges.
"""

import os
import json

import requests

# Load a local .env file if python-dotenv is available so ANTHROPIC_API_KEY /
# OLLAMA_* can live alongside the app without exporting them manually.
try:
    from dotenv import load_dotenv

    load_dotenv()
except Exception:
    pass


# Opus 4.8 is the default; override with ANTHROPIC_MODEL if desired.
DEFAULT_ANTHROPIC_MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-opus-4-8")
DEFAULT_OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "gpt-oss:120b-cloud")


def use_claude():
    """Return True when a Claude API key is configured."""
    return bool(os.environ.get("ANTHROPIC_API_KEY"))


def stream_generate(system, prompt, temperature=0.2, timeout=None):
    """Yield response text chunks for ``prompt`` under ``system``.

    Routes to Claude when ``ANTHROPIC_API_KEY`` is set, otherwise Ollama.
    ``temperature`` and ``timeout`` apply to the Ollama backend only — the
    current Claude models reject sampling parameters.
    """
    if use_claude():
        yield from _stream_claude(system, prompt)
    else:
        yield from _stream_ollama(system, prompt, temperature, timeout)


def _stream_claude(system, prompt):
    try:
        import anthropic
    except ImportError:
        yield ("Error: the 'anthropic' package is not installed. "
               "Run: pip install anthropic")
        return

    try:
        client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env
        max_tokens = int(os.environ.get("ANTHROPIC_MAX_TOKENS", "4096"))
        with client.messages.stream(
            model=DEFAULT_ANTHROPIC_MODEL,
            max_tokens=max_tokens,
            system=system,
            messages=[{"role": "user", "content": prompt}],
        ) as stream:
            for text in stream.text_stream:
                if text:
                    yield text
    except Exception as e:
        yield f"Error connecting to Claude API: {str(e)}"


def _stream_ollama(system, prompt, temperature, timeout):
    ollama_url = os.environ.get(
        "OLLAMA_BASE_URL", "http://localhost:11434"
    ) + "/api/generate"

    payload = {
        "model": DEFAULT_OLLAMA_MODEL,
        "prompt": prompt,
        "system": system,
        "options": {"temperature": temperature},
        "stream": True,
    }

    headers = {}
    api_key = os.environ.get("OLLAMA_API_KEY")
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    kwargs = {"json": payload, "headers": headers, "stream": True}
    if timeout is not None:
        kwargs["timeout"] = timeout

    try:
        with requests.post(ollama_url, **kwargs) as r:
            for line in r.iter_lines():
                if line:
                    try:
                        chunk = json.loads(line.decode("utf-8"))
                        text = chunk.get("response", "")
                        if text:
                            yield text
                    except Exception:
                        continue
    except Exception as e:
        yield f"Error connecting to Ollama API: {str(e)}"
