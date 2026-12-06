import json, os, re

WORD = re.compile(r"[^\W_]+")
MOOD = {
    "happy": "yay", "sad": "hug", "tired": "nap", "anxious": "calm",
    "angry": "vent", "excited": "hype", "lonely": "alone", "bored": "game",
}

def words(text):
    return WORD.findall(text)

def names(text):
    return [w for w in words(text) if w[0].isupper() and w != "I"]

def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for fname in sorted(os.listdir(inp)):
        if not fname.endswith(".in"):
            continue
        with open(os.path.join(inp, fname), encoding="utf-8") as fh:
            case = json.load(fh)
        name = case["name"]
        mood = case["mood"]
        history = case["history"]
        message = case["message"]
        msg_words = {w.lower() for w in words(message)}
        recalled = []
        for line in history:
            if not line.startswith("user: "):
                continue
            text = line[6:]
            line_words = {w.lower() for w in words(text)}
            if any(len(w) >= 3 and w in line_words for w in msg_words):
                for n in names(text):
                    if n not in recalled:
                        recalled.append(n)
        reply = f"Oh {name}, {MOOD[mood]}!"
        if recalled:
            reply += " I remember " + ", ".join(recalled) + "."
        reply += " Always here for you."
        remember = []
        for n in names(message):
            entry = "met " + n
            if entry not in remember:
                remember.append(entry)
        with open(os.path.join(out, fname[:-3] + ".out"), "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"reply": reply, "remember": remember}) + "\n")

if __name__ == "__main__":
    main()
