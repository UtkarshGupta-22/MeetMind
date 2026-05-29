def generate_meeting_insights(result):

    transcript_words = len(
        result.get("transcript","").split()
    )

    actions = len(
        result.get("action_items","").splitlines()
    )

    decisions = len(
        result.get("key_decisions","").splitlines()
    )

    questions = len(
        result.get("open_questions","").splitlines()
    )

    return [
        f"Meeting contains approximately {transcript_words} words.",
        f"{actions} action items were identified.",
        f"{decisions} key decisions were made.",
        f"{questions} open questions remain."
    ]