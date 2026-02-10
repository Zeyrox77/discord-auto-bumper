# 🚀 Discord Multi-Bot Auto Bumper

## Beschreibung

A lightweight, stealthy, and robust Python script designed to automate `/bump` commands for multiple Discord bots (e.g., Disboard, ServerMate) simultaneously.

Optimized for Linux VPS environments (Ubuntu/Debian) with systemd support for 24/7 operation.

⚠️ **DISCLAIMER:**  
This script automates a User Account (Self-Bot). This is against Discord's Terms of Service.  
This project is for educational purposes only.  
The author is not responsible for banned accounts or any other consequences.  
Use at your own risk.

## ✨ Features

- **Multi-Bot Support:** Can trigger slash commands for multiple bots in a sequence.
- **Stealth Mode:**
  - **TLS Fingerprinting:** Mimics a Chrome browser on Windows to avoid detection.
  - **Randomized Intervals:** Waits 2 hours + a random "jitter" (2–15 minutes).
  - **Human-like Delays:** Pauses randomly between different bot commands.
- **No Scraping:** Disables guild member fetching (`chunk_guilds_at_startup=False`) to minimize API traffic.
- **Robustness:** Automatically handles connection drops, timeouts, and restarts.
- **Configurable:** All settings (Tokens, IDs) are stored in a separate JSON file.

## 🛠️ Prerequisites

- Python 3.8 or higher
- A Linux Server (VPS) or local machine
- A Discord User Token

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Zeyrox77/discord-auto-bumper.git
cd discord-auto-bumper
```

### 2. Create a Virtual Environment (Recommended)

This keeps your system clean and prevents conflicts.

```bash
# Install venv if missing
sudo apt update && sudo apt install python3-venv -y

# Create and activate environment
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

This project uses `discord.py-self` to handle user automation.

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

Rename the example config:

```bash
mv config.json.example config.json
```

Edit the configuration file:

```bash
nano config.json
```

Fill in your details:

```json
{
    "user_token": "YOUR_USER_TOKEN_HERE",
    "channel_id": 123456789012345678,
    "bots": [
        {
            "name": "Disboard",
            "id": 302050872383242240
        },
        {
            "name": "OtherBot",
            "id": 987654321098765432
        }
    ]
}
```

- **user_token:** Open Discord in Browser → F12 → Network → Type anything in chat → Look for the request → Copy Authorization header.
- **channel_id:** Right-click the channel in Discord → Copy ID.
- **bots:** Add the Name and the Application ID (Bot User ID) of the bots you want to trigger.

## 🚀 Usage

### Manual Start

To test if everything works:

```bash
python3 main.py
```

### Run as Background Service (Systemd)

To keep the bot running 24/7, even after a server restart.

Create a service file:

```bash
sudo nano /etc/systemd/system/discord-bumper.service
```

Paste the following content (Adjust the paths to match your username/location!):

```ini
[Unit]
Description=Discord Auto Bumper
After=network.target

[Service]
# Replace 'ubuntu' with your username
User=ubuntu
WorkingDirectory=/home/ubuntu/discord-auto-bumper
# Path to python in your venv and path to main.py
ExecStart=/home/ubuntu/discord-auto-bumper/venv/bin/python -u main.py
Restart=always
RestartSec=30

[Install]
WantedBy=multi-user.target
```

Enable and Start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable discord-bumper.service
sudo systemctl start discord-bumper.service
```

Check Status & Logs:

```bash
# Check status
sudo systemctl status discord-bumper.service

# View live logs
journalctl -u discord-bumper.service -f
```

## 🤝 Contributing