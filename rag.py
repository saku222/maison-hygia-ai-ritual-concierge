import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ProductRAG:

    def __init__(self):

        self.product_file = Path("data/products.json")

        with open(
            self.product_file,
            "r",
            encoding="utf-8"
        ) as file:
            self.products = json.load(file)

        self.documents = [
            self._product_to_text(product)
            for product in self.products
        ]

        self.vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        self.product_vectors = (
            self.vectorizer.fit_transform(
                self.documents
            )
        )

    def _product_to_text(self, product):

        return " ".join([
            product["name"],
            product["category"],
            product["description"],
            " ".join(product["ingredients"]),
            product["routine"],
            product["complexity"],
            " ".join(product["tags"])
        ])

    def search(self, query, top_k=3):

        query_vector = (
            self.vectorizer.transform([query])
        )

        similarities = cosine_similarity(
            query_vector,
            self.product_vectors
        )[0]

        top_indices = similarities.argsort()[
            ::-1
        ][:top_k]

        results = []

        for index in top_indices:

            results.append(
                self.products[index]
            )

        return results


if __name__ == "__main__":

    rag = ProductRAG()

    query = "I want a simple evening routine."

    results = rag.search(
        query,
        top_k=3
    )

    print("\nRelevant products:\n")

    for product in results:

        print(
            f"{product['name']} "
            f"- ${product['price']}"
        )