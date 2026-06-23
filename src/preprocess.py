"""
Text preprocessing for Telugu-English code-switched YouTube comments.

Cleans raw comments (removes emojis, URLs, mentions, punctuation, numbers)
tokenizes, and saves cleaned output to data/cleaned_comments.txt.

Usage
-----
    python3 src/preprocess.py
    python3 src/preprocess.py --input data/comments.txt --output data/cleaned_comments.txt
"""

import argparse
import re
import string

import emoji
import nltk
from nltk.tokenize import word_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

# Emoji characters that survive standard unicode ranges and need manual removal
_UNWANTED_EMOJI = {
    "🥰", "🤣", "🤗", "🤣🤣", "🤣🤣🤣", "🥰🥰", "🤩", "🤔", "🚩", "🤝",
    "🤦", "🫂", "🥰🥰🥰", "🤣🤣🤣🤣🤣", "🤣🤣🤣🤣", "🤦\u200d", "🤷\u200d",
    "🤔🤔🤔", "🤞", "🤌", "🥺", "🤤🤤", "🤡", "\u200d\u200d",
    "🥰🥰🥰🥰🥰🥰", "🥲", "🤩🤩", "🫂🫂", "🥲\U0001f979", "🚩🚩",
    "🤩🥰", "🧡🤍", "🤯", "\u200d🩹", "🤘", "🤦\u200d🤦\u200d🤦\u200d",
    "🤤", "🥰🥰🥰🥰", "🧠",
}

_EMOJI_PATTERN = re.compile(
    "["
    "\U0001F600-\U0001F64F"
    "\U0001F300-\U0001F5FF"
    "\U00002700-\U000027BF"
    "\U000024C2-\U0001F251"
    "]+",
    flags=re.UNICODE,
)


def clean_text(text: str) -> str:
    """
    Remove emojis, URLs, mentions, hashtags, punctuation, and digits.
    Returns cleaned, whitespace-normalised string.
    """
    text = _EMOJI_PATTERN.sub("", text)
    text = re.sub(r"http\S+|www\S+|https\S+", "", text)
    text = re.sub(r"@\w+|#\w+", "", text)
    text = re.sub(f"[{re.escape(string.punctuation)}]", "", text)
    text = re.sub(r"\d+", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    text = emoji.replace_emoji(text, replace="")
    return text


def tokenize(text: str) -> list[str]:
    """Lowercase and word-tokenize a cleaned comment."""
    text = text.lower()
    text = re.sub(f"[{re.escape(string.punctuation)}]", "", text)
    return word_tokenize(text)


def remove_residual_emoji(tokens: list[str]) -> list[str]:
    """Drop any tokens that are in the known residual emoji set."""
    return [t for t in tokens if t not in _UNWANTED_EMOJI]


def preprocess_file(input_path: str, output_path: str) -> int:
    """
    Read raw comments from input_path, clean and tokenize each line,
    and write space-joined tokens to output_path.

    Returns:
        Number of non-empty comments written.
    """
    with open(input_path, "r", encoding="utf-8") as f:
        raw_comments = f.readlines()

    print(f"Loaded {len(raw_comments)} raw comments from {input_path}")

    cleaned = []
    for comment in raw_comments:
        tokens = tokenize(clean_text(comment))
        tokens = remove_residual_emoji(tokens)
        if tokens:
            cleaned.append(tokens)

    with open(output_path, "w", encoding="utf-8") as f:
        for tokens in cleaned:
            f.write(" ".join(tokens) + "\n")

    print(f"Saved {len(cleaned)} cleaned comments → {output_path}")
    return len(cleaned)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Preprocess Telugu-English YouTube comments.")
    parser.add_argument("--input",  default="data/comments.txt")
    parser.add_argument("--output", default="data/cleaned_comments.txt")
    args = parser.parse_args()
    preprocess_file(args.input, args.output)
