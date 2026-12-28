import datetime
import json
import os
import random
import time
import requests

# --- CONFIGURATION ---
DISCORD_WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK_URL")
HISTORY_FILE = "story_history.json"
FLOW_URL = "https://flow.google"

# Master character style lock so Veo 3 keeps the same blocky Roblox avatars across scenes
STYLE_LOCK = (
    "3D Roblox blocky avatar animation style, smooth cinematic camera, vibrant lighting, "
    "9:16 vertical aspect ratio, expressive faces, natural voice dialogue and ambient game sound effects."
)

# 5-scene romance arcs (~6-8s per Veo 3 clip = 30-40s TikTok/Reels video)
ROMANCE_STORIES = [
    {
        "title": "Midnight Bridge Confession",
        "part1": [
            (
                "Scene 1 (Start in Flow — 9:16, Veo 3)",
                f"{STYLE_LOCK} In the Roblox game '{{game}}', a blocky girl avatar with long brown hair and a pastel pink hoodie walks alone into a glowing golden sunset plaza. She looks around nervously and says softly, 'I only joined to relax... why is my heart beating so fast?'"
            ),
            (
                "Scene 2 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly from the last frame, a blocky boy avatar with messy black hair and a dark blue varsity jacket walks up to her holding a glowing red rose. He smiles shyly and says, 'Hey... I saw you standing here alone. This is for you.'"
            ),
            (
                "Scene 3 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing the story, the same two blocky Roblox avatars sit together on a wooden bench under pink cherry blossom trees at twilight as glowing petals drift down. The girl laughs softly and says, 'I cannot believe we have been talking for four hours.'"
            ),
            (
                "Scene 4 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, the sky turns starry night with floating lanterns. The boy avatar stands up, looks back at the girl avatar with a warm smile, and says, 'I have to log off... but promise me you will meet me on the bridge tomorrow at midnight.'"
            ),
            (
                "Scene 5 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, the two blocky Roblox avatars wave goodbye on a sparkling bridge lit with fairy lights as golden sparkles drift past the camera. The girl whispers to the camera, 'Should I go tomorrow? Follow for Part 2!'"
            ),
        ],
        "part2": [
            (
                "Scene 1 (Start in Flow — 9:16, Veo 3)",
                f"{STYLE_LOCK} Part 2 in the Roblox game '{{game}}': the blocky girl avatar with long brown hair and a pastel pink hoodie walks onto a quiet moonlit bridge lined with glowing lanterns at midnight. She hugs her arms and whispers, 'It is midnight... where is he?'"
            ),
            (
                "Scene 2 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, soft evening rain begins to fall under a glowing streetlamp on the empty bridge. The girl avatar looks down sadly and says, 'Maybe he forgot about me.'"
            ),
            (
                "Scene 3 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, bright colorful fireworks suddenly explode across the night sky. The blocky boy avatar in the dark blue varsity jacket runs out from behind the trees toward her shouting, 'Wait! I am right here!'"
            ),
            (
                "Scene 4 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, the boy takes her hand and leads her into a secret glowing flower garden filled with floating heart particles. He smiles and says, 'I spent all day building this just for us.'"
            ),
            (
                "Scene 5 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, the same two blocky Roblox avatars dance together under warm fairy lights beside a sparkling lake as the sun rises. The girl smiles and says, 'Best night ever. Comment what should happen in Part 3!'"
            ),
        ],
    },
    {
        "title": "Secret Locker Notes",
        "part1": [
            (
                "Scene 1 (Start in Flow — 9:16, Veo 3)",
                f"{STYLE_LOCK} In the Roblox game '{{game}}', a blocky girl avatar with blonde hair and a white sweater peeks around a colorful sunlit town corner holding a glowing pink envelope. She whispers, 'He has no idea I have been leaving him secret notes all week.'"
            ),
            (
                "Scene 2 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, she tiptoes up to a pastel blue house and carefully places the glowing pink heart envelope onto the mailbox, looking around to make sure nobody sees her."
            ),
            (
                "Scene 3 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, just as she turns to walk away, the front door swings wide open. A blocky boy avatar with brown hair and a green hoodie steps out, freezing in surprise as they lock eyes."
            ),
            (
                "Scene 4 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, the boy avatar picks up the glowing pink envelope from the mailbox, looks up at her with a bright smile, and says, 'Wait... so it really was you this whole time?'"
            ),
            (
                "Scene 5 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, golden sparkles float through the sunlit street as both blocky Roblox avatars blush and smile at each other. She whispers, 'My heart just stopped... follow for Part 2!'"
            ),
        ],
        "part2": [
            (
                "Scene 1 (Start in Flow — 9:16, Veo 3)",
                f"{STYLE_LOCK} Part 2 in the Roblox game '{{game}}': the blocky boy avatar in the green hoodie gently grabs the hand of the blocky girl avatar in the white sweater and says, 'Come with me, I want to show you something!'"
            ),
            (
                "Scene 2 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, the two blocky Roblox avatars run hand in hand down a vibrant sunset street laughing together as warm orange sunlight fills the sky."
            ),
            (
                "Scene 3 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, they arrive at a cozy neon-lit rooftop cafe overlooking the glowing city map. On the table are all five of her glowing pink envelopes arranged in the shape of a heart."
            ),
            (
                "Scene 4 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, they sit across from each other with steaming cups of hot cocoa under warm fairy lights. The boy smiles and says, 'I kept every single one. I was waiting all week for you to say hi.'"
            ),
            (
                "Scene 5 (Click Scene -> + -> Expand)",
                f"{STYLE_LOCK} Continuing directly, the camera pulls back to a wide romantic shot of the two blocky Roblox avatars watching the starry purple sky from the glowing rooftop. She says, 'Drop a heart if you want a Part 3!'"
            ),
        ],
    },
]

def load_history() -> dict:
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return {}

def save_history(data: dict):
    with open(HISTORY_FILE, "w") as f:
        json.dump(data, f, indent=2)

def get_trending_roblox_game() -> str:
    try:
        res = requests.get("https://api.rolimons.com/games/v1/gamelist", timeout=10).json()
        if res.get("success"):
            top_game = max(res["games"].values(), key=lambda g: g[1])
            return top_game[0]
    except Exception:
        pass
    return "Brookhaven RP"

def post_discord(text: str):
    if not DISCORD_WEBHOOK_URL:
        print("ERROR: DISCORD_WEBHOOK_URL is not set.")
        return
    res = requests.post(DISCORD_WEBHOOK_URL, json={"content": text}, timeout=15)
    if res.status_code not in (200, 204):
        print(f"Discord error ({res.status_code}): {res.text}")

def run_morning_reminder():
    today = str(datetime.date.today())
    history = load_history()

    if history.get("part") == 1 and history.get("force_part_2"):
        part = 2
        story_idx = history["story_index"]
        game_name = history["game"]
    else:
        part = 1
        story_idx = random.randrange(len(ROMANCE_STORIES))
        game_name = get_trending_roblox_game()

    story = ROMANCE_STORIES[story_idx]
    scenes = story[f"part{part}"]

    # 1. Send the Morning Reminder Header
    header = (
        f"☀️ **Good Morning! Time to use your daily Google Flow allowance!**\n"
        f"🎬 **Today's Story:** {story['title']} — **Part {part}**\n"
        f"🔥 **Trending Roblox Game:** {game_name}\n"
        f"🔗 **Open Google Flow:** {FLOW_URL}\n\n"
        f"**Quick Steps (3 mins):**\n"
        f"1. Set Aspect Ratio to **9:16** and Model to **Veo 3**.\n"
        f"2. Paste **Scene 1** below and hit Generate.\n"
        f"3. Click **Scene → drag to end → + → Expand** and paste Scenes 2–5 one by one!"
    )
    post_discord(header)
    time.sleep(1)

    # 2. Send each scene as its own clean copyable message
    for label, prompt_template in scenes:
        prompt = prompt_template.format(game=game_name)
        post_discord(f"**{label}**\n```{prompt}```")
        time.sleep(0.8)

    save_history({
        "date": today,
        "game": game_name,
        "story_index": story_idx,
        "part": part,
        "force_part_2": False,
    })
    print(f"Morning reminder + 5 Veo 3 prompts sent to Discord for {game_name} (Part {part})!")

if __name__ == "__main__":
    run_morning_reminder()
