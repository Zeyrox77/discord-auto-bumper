import discord
import asyncio
import random
import json
import os
import sys

# --- LOAD CONFIGURATION ---
def load_config():
    if not os.path.exists("config.json"):
        print("❌ Error: config.json not found! Please rename 'config.json.example' to 'config.json' and fill in your data.")
        sys.exit(1)
    
    with open("config.json", "r") as f:
        return json.load(f)

config = load_config()

# --- SETUP VARIABLES ---
USER_TOKEN = config["user_token"]
CHANNEL_ID = int(config["channel_id"])
BOTS = config["bots"]

class DualBumper(discord.Client):
    async def on_ready(self):
        print(f'✅ Logged in as {self.user}')
        print(f'🤖 Target Channel ID: {CHANNEL_ID}')
        print(f'🚀 Initializing Bump Loop...')
        self.loop.create_task(self.bump_loop())

    async def trigger_slash_command(self, channel, bot_id, bot_name, command_name="bump"):
        """
        Attempts to find and trigger a slash command for a specific bot.
        """
        found = False
        try:
            # Fetch application commands (fix for discord.py-self bug)
            commands = await channel.application_commands()
            
            for command in commands:
                if command.application_id == int(bot_id) and command.name == command_name:
                    try:
                        await command(channel)
                        print(f"✅ Triggered /{command_name} for {bot_name} (ID: {bot_id})")
                        found = True
                        break
                    except Exception as e:
                        print(f"❌ Failed to trigger {bot_name}: {e}")
            
            if not found:
                print(f"⚠️ Command '/{command_name}' not found for {bot_name}. Is the bot in this channel?")
                
        except Exception as e:
            print(f"❌ Critical Error searching commands: {e}")

    async def bump_loop(self):
        await self.wait_until_ready()
        channel = self.get_channel(CHANNEL_ID)
        
        if not channel:
            print(f"❌ Critical: Channel with ID {CHANNEL_ID} not found or no access!")
            await self.close()
            return

        while not self.is_closed():
            print("\n--- 🔄 Starting Bump Cycle ---")
            
            for bot in BOTS:
                await self.trigger_slash_command(channel, bot["id"], bot["name"])
                
                # Human-like delay between different bots (5-15 seconds)
                delay = random.randint(5, 15)
                print(f"💤 Sleeping {delay}s before next bot...")
                await asyncio.sleep(delay)

            # Calculate next cycle wait time
            # 2 Hours (7200s) + Random Jitter (2-15 minutes) to avoid detection
            base_wait = 7200
            jitter = random.randint(120, 900)
            total_wait = base_wait + jitter
            
            print(f"⏳ Cycle finished. Next bump in {total_wait/60:.1f} minutes.")
            await asyncio.sleep(total_wait)

# Initialize Client with chunk_guilds_at_startup=False to prevent scraping/bans
client = DualBumper(chunk_guilds_at_startup=False)

try:
    client.run(USER_TOKEN)
except Exception as e:
    print(f"❌ Login Failed: {e}")