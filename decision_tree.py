def validate_input(value, valid_list, field_name):
    if value not in valid_list:
        raise ValueError(f"Invalid {field_name}: {value}. Allowed: {valid_list}")

def daily_reflection(mood, energy, productivity, progress):
    VALID_MOODS = ["good", "neutral", "bad"]
    VALID_ENERGY = ["high", "low"]
    VALID_PRODUCTIVITY = ["high", "low"]
    VALID_PROGRESS = ["on-track", "behind"]

    validate_input(mood, VALID_MOODS, "mood")
    validate_input(energy, VALID_ENERGY, "energy")
    validate_input(productivity, VALID_PRODUCTIVITY, "productivity")
    validate_input(progress, VALID_PROGRESS, "progress")

    if mood == "bad":
        if energy == "low":
            return "Take rest, do light tasks, focus on recovery."
        else:
            return "Do a short focused task and reset emotionally."

    elif mood == "neutral":
        if productivity == "low":
            return "Plan your day and complete small tasks."
        else:
            return "Maintain momentum and continue current work."

    elif mood == "good":
        if progress == "on-track":
            return "Push harder and maximize output."
        else:
            return "Do a focused sprint on important pending tasks."

    return "Unexpected case"

if __name__ == "__main__":
    print("=== Daily Reflection System ===")

    mood = input("Enter mood (good/neutral/bad): ").lower()
    energy = input("Enter energy (high/low): ").lower()
    productivity = input("Enter productivity (high/low): ").lower()
    progress = input("Enter progress (on-track/behind): ").lower()

    try:
        result = daily_reflection(mood, energy, productivity, progress)
        print("\nSuggested Action:", result)
    except Exception as e:
        print("Error:", e)
