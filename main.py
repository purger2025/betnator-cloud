import config
import asyncio
import re
from telethon import TelegramClient, events

# --- LATTICE KEYS (SECTOR 3 - MASTER) ---
KEY_7 = "3f1136e56f502a4ed4ef0f359f587b83"
KEY_8 = "20385e729b5e6bbf6539591720db56c7"
KEY_9 = "e9f606562305455e8f3b6555972d0327"
KEY_10 = "577af1ee0ef0e1fbedf4831b4dd03fde"

print(f"\033[1;32m[TRINITY ENGINE] COMPILER INITIALIZED")
print(f"KEYS LOADED: {KEY_7[:6]}... (VERIFIED)")
print(f"MODE: 3-ODD ACCUMULATOR (10 MIN INTERVAL)\033[0m")

client = TelegramClient('session_trinity', config.API_ID, config.API_HASH)
pick_buffer = []

# --- LISTENER ---
@client.on(events.NewMessage(chats=config.CHANNEL_LIVE))
async def collector(event):
    text = event.raw_text
    if "PICK:" in text:
        # Clean the pick name for the slip
        match = re.search(r"PICK:\s*(.*)", text)
        if match:
            clean_pick = match.group(1).split("\n")[0].strip()
            pick_buffer.append(clean_pick)
            print(f"\033[0;32m[+] BUFFERED: {clean_pick} (Total: {len(pick_buffer)})\033[0m")

# --- BROADCASTER ---
async def broadcaster():
    while True:
        # WAIT 10 MINUTES
        await asyncio.sleep(600) 
        
        if len(pick_buffer) >= 3:
            # Take last 3
            selections = pick_buffer[-3:]
            
            slip = (
                "🚨 **TRINITY 10-MINUTE SLIP** 🚨\n"
                "════════════════════\n"
                f"1️⃣ {selections[0]}\n"
                f"2️⃣ {selections[1]}\n"
                f"3️⃣ {selections[2]}\n"
                "════════════════════\n"
                "⏱ *Strike Fast - Odds Decay Instantly*"
            )
            
            # Send to your channel
            try:
                await client.send_message(config.CHANNEL_OUTPUT, slip)
                print(f"\033[1;33m[SENT] Accumulator Posted to Channel.\033[0m")
            except Exception as e:
                print(f"[ERROR] Could not post: {e}")
            
            pick_buffer.clear()
        else:
            print("[WAIT] Buffer filling...")

with client:
    client.loop.create_task(broadcaster())
    client.run_until_disconnected()
