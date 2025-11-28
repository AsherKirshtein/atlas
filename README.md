# AI Home Assistant Backend

A FastAPI-based backend for a ChatGPT-powered "Jarvis"/Alexa-style assistant,
designed to run inside a Proxmox VM.

## Setup (local or on server)

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env .env             # then edit .env with your OpenAI key
