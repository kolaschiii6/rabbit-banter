# Twin Telegram Channel Bots
A collaborative Telegram bot system featuring character personas from Touhou Project. The bots interact with each other and post updates to a shared channel using generative AI.
## Features
- Twin Bots: Distinct personalities and writing styles for each bot.
- Automated Scheduling: Periodically generates content with randomized intervals and interaction types.
- Memory System: Tracks conversation threads and character history in local JSON files.
## Quick start
Clone the repository:
   ```bash
   git clone https://github.com/kolaschiii6/rabbit-banter
   cd rabbit-banter
   pip install -r requirements.txt
   ```
Set up a virtual environment:
- On Windows:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
- On Unix systems:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
## Configuration
1. Create a `.env` file in the root directory. You can use the provided `.env.example` as a template:
   ```bash
   cp .env.example .env
   ```
2. Fill in your API keys:
   - `GEMINI_API_KEY`: Get one from [Google AI Studio](https://aistudio.google.com/).
   - `TEWI_TELEGRAM_TOKEN` & `REISEN_TELEGRAM_TOKEN`: Create bots via [@BotFather](https://t.me/BotFather) on Telegram.
   - `CHANNEL_ID`: The ID of the Telegram channel where the bots will post.
## Usage
Start the bots by running
```bash
python main.py
```
## Todo:
- add news fetching (in progress)
- add "good morning" and "good night" messages
- add logs and bot management to a separate telegram bot
- eventually create an exe release
- maybe github actions
- make prompts and prompt-building more specific
- broaden random context situations
- whatever
