import json, os, re

MOOD = {
    "happy": "yay", "sad": "hug", "tired": "rest", "anxious": "breathe",
    "angry": "vent", "excited": "woohoo", "lonely": "together",
    "bored": "game",
}
WORD = re.compile(r"[^\W_]+")


def words(text):
    return WORD.findall(text)


def names_in(text):
    return [w for w in words(text) if w != "I" and w[:1].isupper()]


def answer(case):
    heard = {w.lower() for w in words(case["message"]) if len(w) > 2}
    recalled = []
    for line in case["history"]:
        if line.startswith("user: "):
            body = line[6:]
            if heard & {w.lower() for w in words(body) if len(w) > 2}:
                for n in names_in(body):
                    if n not in recalled:
                        recalled.append(n)
    mood_word = MOOD.get(case["mood"], "yay")
    if recalled:
        reply = f"{case['name']}, {mood_word}. i remember {', '.join(recalled)}."
    else:
        reply = f"{case['name']}, {mood_word}. i am here with you."
    previous = [h[11:] for h in case["history"] if h.startswith("companion: ")]
    if previous and [w.lower() for w in words(reply)] == [
        w.lower() for w in words(previous[-1])
    ]:
        reply += " truly."
    fresh = []
    for n in names_in(case["message"]):
        if n not in fresh:
            fresh.append(n)
    if len(fresh) > 10:
        fresh = fresh[:9] + [" ".join(fresh[9:])]
    return {"reply": reply, "remember": fresh}


def main():
    os.makedirs("/output", exist_ok=True)
    for name in sorted(os.listdir("/input")):
        if name.endswith(".in"):
            with open(f"/input/{name}", encoding="utf-8") as fh:
                case = json.load(fh)
            with open(f"/output/{name[:-3]}.out", "w", encoding="utf-8") as fh:
                fh.write(json.dumps(answer(case), ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
