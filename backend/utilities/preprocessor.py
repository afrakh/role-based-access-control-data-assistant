import re

GREETINGS = {
    "hi",
    "hii",
    "hello",
    "hey",
    "yo",
    "good morning",
    "good afternoon",
    "good evening",
}

FAREWELLS = {
    "bye",
    "goodbye",
    "see you",
    "take care",
    "catch you later",
}

THANKS = {
    "thanks",
    "thank you",
    "thx",
    "ty",
    "thanks a lot",
}


def normalize(text: str) -> str:

    text = text.casefold()

    text = re.sub(
        r"[^\w\s]",
        "",
        text,
    )

    text = re.sub(
        r"(.)\1{2,}",
        r"\1\1",
        text,
    )

    text = re.sub(
        r"\s+",
        " ",
        text,
    )

    return text.strip()


def classify_simple_intent(question: str):

    cleaned = normalize(question)

    if cleaned in GREETINGS:
        return "GREETING"

    if cleaned in FAREWELLS:
        return "FAREWELL"

    if cleaned in THANKS:
        return "THANKS"

    return None


def should_run_prompt_guard(question: str) -> bool:
    intent = classify_simple_intent(question)
    return intent is None