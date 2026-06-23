"""
Train a Skip-Gram Word2Vec model on cleaned Telugu-English comments.

Reads tokenized comments from data/cleaned_comments.txt, trains a Gensim
Word2Vec model with Skip-Gram (sg=1), and saves the model to model/.

Usage
-----
    python3 src/train.py
    python3 src/train.py --input data/cleaned_comments.txt --output model/telugu_english_skipgram.model
    python3 src/train.py --vector-size 200 --window 7 --epochs 20
"""

import argparse
import os

from gensim.models import Word2Vec


def load_tokenized_comments(path: str) -> list[list[str]]:
    """Load space-separated token lines from cleaned_comments.txt."""
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip().split() for line in f if line.strip()]


def train_skipgram(
    tokenized_comments: list[list[str]],
    vector_size: int = 100,
    window: int = 5,
    min_count: int = 2,
    workers: int = 4,
    epochs: int = 10,
) -> Word2Vec:
    """
    Train a Skip-Gram Word2Vec model.

    Args:
        tokenized_comments: List of token lists (one per comment).
        vector_size:        Dimensionality of word vectors.
        window:             Context window size.
        min_count:          Ignore words with total frequency below this.
        workers:            Parallel threads for training.
        epochs:             Training passes over the corpus.

    Returns:
        Trained Gensim Word2Vec model.
    """
    print(f"Training Skip-Gram Word2Vec on {len(tokenized_comments)} comments…")
    model = Word2Vec(
        sentences=tokenized_comments,
        vector_size=vector_size,
        window=window,
        min_count=min_count,
        sg=1,           # Skip-Gram (sg=0 would be CBOW)
        workers=workers,
        epochs=epochs,
    )
    print(f"Vocabulary size: {len(model.wv)} words")
    return model


def save_model(model: Word2Vec, output_path: str) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    model.save(output_path)
    print(f"Model saved → {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train Skip-Gram Word2Vec on Telugu-English comments.")
    parser.add_argument("--input",       default="data/cleaned_comments.txt")
    parser.add_argument("--output",      default="model/telugu_english_skipgram.model")
    parser.add_argument("--vector-size", type=int, default=100)
    parser.add_argument("--window",      type=int, default=5)
    parser.add_argument("--min-count",   type=int, default=2)
    parser.add_argument("--epochs",      type=int, default=10)
    parser.add_argument("--workers",     type=int, default=4)
    args = parser.parse_args()

    comments = load_tokenized_comments(args.input)
    model    = train_skipgram(
        comments,
        vector_size=args.vector_size,
        window=args.window,
        min_count=args.min_count,
        workers=args.workers,
        epochs=args.epochs,
    )
    save_model(model, args.output)
