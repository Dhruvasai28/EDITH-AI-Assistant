# EDITH 1.0

**A Windows study assistant that runs on your laptop.** Turn a PDF into a practice quiz, check the passages behind an answer, or ask about an error in a screenshot. Local chat and PDF search work offline after setup.

[Install EDITH](#install-edith) · [Try Study Mode](#try-study-mode) · [Privacy](#privacy-and-sharing) · [Demo guide](DEMO.md)

![EDITH home with the assistant on standby, system usage and voice controls](edith-home.png)

## Install EDITH

You'll need Windows 11, 64-bit [Python 3.12 or newer](https://www.python.org/downloads/windows/) with the Python launcher and Tk, and [Ollama](https://ollama.com/download/windows).

1. [Download the source ZIP](https://github.com/Dhruvasai28/EDITH-AI-Assistant/archive/refs/heads/main.zip). Extract it into a permanent, writable folder outside cloud sync.
2. Open Ollama, then double-click **Setup_EDITH.cmd** inside the extracted folder. Setup checks dependencies and downloads the Qwen 2.5 1.5B model if needed (about 1 GB).
3. Launch **EDITH 1.0** from your desktop. The interface opens in an Edge app window or your default browser.

Already using Nova Plus? Close it and back up your databases privately before placing the release files beside your existing `.venv` and `jarvis.db`.

## Try Study Mode

Import a PDF with selectable text in **Documents**. Open **Tools → Study**, pick the PDF and choose **Notes**, **Quiz** or **Plan**. Try a specific topic such as “satellite imagery” and expand **Check PDF excerpts** to compare the answer with the source.

![Study Mode generating revision notes about a local AI memory system](edith-study.png)

Leaving the topic blank samples up to six passages. A long document may contain important material outside that sample. The plan covers a single hour of revision.

## What else can EDITH do?

| Where | Try it |
| --- | --- |
| Chat | Say “My favourite subject is physics.” Approve the memory suggestion, then ask about it in a new chat. |
| Tools → Screen | Press **Win + Shift + S**, crop an error message and paste it with **Ctrl + V**. Review the text before sending. Windows OCR reads text only. |
| Actions | Enter “system status” or “open calculator” and review the confirmation. File search covers Desktop, Documents and Downloads. |
| Tools → Web | Search for a public topic and open the linked sources to verify the summary. If a provider blocks the search, use the browser link. |

<details>
<summary>See Web search while EDITH summarises the results</summary>

![Web search showing source links and snippets while the local summary is in progress](edith-web.png)

</details>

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

Run `.venv\Scripts\python.exe -m pip install reportlab` for the sample PDF fixture, then `.venv\Scripts\python.exe test_edition.py`. Tests use temporary databases and simulated model and search responses. Windows audio, OCR, shortcuts, actual model output and live search require separate checks.
