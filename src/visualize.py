"""
Visualize word embeddings from the trained Skip-Gram model.

Uses PCA to project word vectors to 2D and plots the query word
alongside its top-N most similar words.

Usage
-----
    python3 src/visualize.py --word super
    python3 src/visualize.py --word enti --topn 10
    python3 src/visualize.py --words skit cinema enti repu super
"""

import argparse
import os

import matplotlib.pyplot as plt
from gensim.models import Word2Vec
from sklearn.decomposition import PCA


def load_model(model_path: str) -> Word2Vec:
    print(f"Loading model from {model_path}…")
    return Word2Vec.load(model_path)


def visualize_word(model: Word2Vec, word: str, topn: int = 5, save_dir: str | None = None) -> None:
    """
    Print similar words and plot a 2D PCA embedding for the given word.

    Args:
        model:    Loaded Word2Vec model.
        word:     Query word to visualize.
        topn:     Number of similar words to show.
        save_dir: If provided, saves the plot as a PNG here instead of showing it.
    """
    if word not in model.wv:
        print(f"'{word}' not in vocabulary — skipping.")
        return

    similar = model.wv.most_similar(word, topn=topn)

    print(f"\nWords most similar to '{word}':")
    for w, score in similar:
        print(f"  {w}: {score:.4f}")

    words   = [word] + [w for w, _ in similar]
    vectors = [model.wv[w] for w in words]

    pca    = PCA(n_components=2)
    coords = pca.fit_transform(vectors)

    plt.figure(figsize=(6, 6))
    plt.scatter(coords[:, 0], coords[:, 1], color="steelblue")

    for i, w in enumerate(words):
        plt.annotate(
            w,
            xy=(coords[i, 0], coords[i, 1]),
            fontsize=10,
            color="black" if i > 0 else "red",   # highlight query word in red
        )

    plt.title(f"2D PCA — Skip-Gram embeddings for '{word}'")
    plt.tight_layout()

    if save_dir:
        os.makedirs(save_dir, exist_ok=True)
        path = os.path.join(save_dir, f"embedding_{word}.png")
        plt.savefig(path, dpi=150)
        print(f"Saved plot → {path}")
    else:
        plt.show()

    plt.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Visualize Skip-Gram word embeddings.")
    parser.add_argument("--model",   default="model/telugu_english_skipgram.model")
    parser.add_argument("--word",    default=None,  help="Single word to visualize.")
    parser.add_argument("--words",   nargs="+",     help="Multiple words to visualize.")
    parser.add_argument("--topn",    type=int, default=5)
    parser.add_argument("--save-dir", default=None, help="Save plots here instead of showing.")
    args = parser.parse_args()

    model = load_model(args.model)

    words_to_plot = args.words or ([args.word] if args.word else ["skit", "cinema", "enti", "repu", "super"])

    for word in words_to_plot:
        visualize_word(model, word, topn=args.topn, save_dir=args.save_dir)
