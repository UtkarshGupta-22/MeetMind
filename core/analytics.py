import re

def safe_count(text):

    if not text:
        return 0

    text = text.lower().strip()

    invalid = [
        "no action items found",
        "no key decisions found",
        "no open questions found"
    ]

    if any(x in text for x in invalid):
        return 0

    return len([
        line
        for line in text.splitlines()
        if line.strip()
    ])


def get_meeting_analytics(result):

    transcript = result.get("transcript", "")

    word_count = len(transcript.split())

    sentence_count = len(
        re.findall(r'[.!?]+', transcript)
    )

    estimated_minutes = round(word_count / 130)

    action_count = safe_count(
        result.get("action_items", "")
    )

    decision_count = safe_count(
        result.get("key_decisions", "")
    )

    question_count = safe_count(
        result.get("open_questions", "")
    )

    return {
        "word_count": word_count,
        "sentence_count": sentence_count,
        "duration_estimate": estimated_minutes,
        "action_count": action_count,
        "decision_count": decision_count,
        "question_count": question_count
    }