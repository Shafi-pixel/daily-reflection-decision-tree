from decision_tree import daily_reflection

def simple_ai_parser(user_input):
    text = user_input.lower()

    mood = "neutral"
    energy = "low"
    productivity = "low"
    progress = "behind"

    if "happy" in text or "good" in text:
        mood = "good"
    elif "tired" in text or "sad" in text or "bad" in text:
        mood = "bad"

    if "energetic" in text or "active" in text:
        energy = "high"

    if "productive" in text or "completed" in text:
        productivity = "high"

    if "on track" in text:
        progress = "on-track"

    return mood, energy, productivity, progress


def ai_agent():
    print("=== AI Reflection Agent ===")
    user_input = input("Describe your day: ")

    if not user_input.strip():
        print("Please provide valid input.")
        return

    mood, energy, productivity, progress = simple_ai_parser(user_input)

    result = daily_reflection(mood, energy, productivity, progress)

    print("\n--- Analysis ---")
    print(f"Mood: {mood}")
    print(f"Energy: {energy}")
    print(f"Productivity: {productivity}")
    print(f"Progress: {progress}")

    print("\nSuggested Action:", result)


if __name__ == "__main__":
    ai_agent()
