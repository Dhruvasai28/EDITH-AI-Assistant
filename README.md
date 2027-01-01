# EDITH 1.0

A Windows study assistant with local chat, PDF retrieval and optional web search. The desktop shortcut opens the interface in an Edge app window or the default browser.

## Quick start

Use Windows 11, 64-bit [Python](https://www.python.org/downloads/windows/) 3.12 or newer with the Python launcher and Tk, and [Ollama](https://ollama.com/download/windows). No VS Code or paid API key is needed.

1. Extract the entire ZIP to a permanent, writable folder outside cloud sync. For an existing Nova Plus setup, close it and extract beside your existing .venv and jarvis.db to reuse your data. Back up those databases privately first.
2. Launch Ollama. Double-click Setup_EDITH.cmd. It checks the local Python environment, installs missing core packages and downloads qwen2.5:1.5b through Ollama if needed. The model is about 1 GB. Internet is required for missing dependencies.
3. Open the EDITH 1.0 desktop shortcut. Enter a preferred name or skip. Return to Memory to edit saved facts.
4. Ask a question in Chat. Try “My favourite subject is physics.” Choose Save or Skip. Test recall in a new chat.
5. Import a text PDF in Documents, then select Tools → Study. Choose Notes, Quiz or Plan. Enter a topic for focused retrieval. An empty query samples up to six passages and can miss pages.
6. In Tools → Screen paste a cropped screenshot with Ctrl + V after Win + Shift + S. Review extracted text before submitting. Windows OCR reads text only. If unavailable, paste the text directly.
7. In Tools → Web enter a public query. Review source links to verify generated summaries. Search providers can block automated requests. A manual search link is included.
8. In Actions try “system status” or “open calculator”. Commands require confirmation. File search covers standard Desktop, Documents and Downloads folders. Screenshots capture the primary display and save under screenshots.

## Optional voice

Spoken replies use Windows voices. If Zira is unavailable, choose David in Settings or switch speech off. Existing Nova Plus users with working voice can keep their setup.

For a new installation, run Optional_Voice.cmd to install dictation dependencies and cache Whisper tiny.en. Press F8, speak for up to six seconds, review, then send. For optional wake detection, download a small English model from [Vosk](https://alphacephei.com/vosk/models) and extract it so model/am and model/conf sit beside edith_app.py. Turn on Wake word when wanted. Recognition varies by microphone and accent.

## How it works

The HTML, CSS and JavaScript interface calls a Python server bound to the loopback address. It checks the session token and browser origin. Ollama runs Qwen locally. PDF text is split into overlapping word groups and stored with page numbers in SQLite FTS5. Search ranks excerpts with BM25. Model responses can contain mistakes. Verify important answers against the original pages.

Memory suggestions use patterns for common facts, followed by explicit approval. Chat history is saved independently. Skipping a suggestion still leaves the message in history until the conversation is deleted.

## Privacy and sharing

Local databases, PDFs, screenshots and preferences are stored unencrypted in the app folder. Screen OCR temporarily writes the selected image to disk. Web queries go to DuckDuckGo and may fall back to Bing. Opening sites and model downloads also use the internet. Keep secrets out of prompts and web searches. Anyone with access to the folder can read the files.

Share the original clean ZIP. Publish from a fresh extraction before running setup. Keep personal working folders private. Removing the desktop shortcut leaves local data intact.

## Development

The project was built with substantial AI assistance for code generation, debugging and documentation. Product direction, integration and hands-on laptop tests guided revisions.

Run `.venv\\Scripts\\python.exe -m pip install reportlab` for the sample PDF fixture, then `.venv\\Scripts\\python.exe test_edition.py`. Tests use temporary databases and simulated model and search responses. Windows audio, OCR, shortcuts, actual model output and live search require separate checks.
