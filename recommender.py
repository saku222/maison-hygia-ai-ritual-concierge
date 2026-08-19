def calculate_score(product, preferences):
    """
    Customer-first recommendation scoring.

    Maximum score = 100.
    Business value is intentionally limited to 5%.
    """

    score = 0

    # ------------------------------------------------
    # 1. Customer Need Match — 35 points
    # ------------------------------------------------

    customer_need = preferences.get("need", "").lower()
    product_text = (
        product["name"] + " " +
        product["description"] + " " +
        " ".join(product["tags"])
    ).lower()

    if customer_need:
        need_words = customer_need.split()

        matching_words = sum(
            1 for word in need_words
            if word in product_text
        )

        if matching_words > 0:
            score += min(
                35,
                (matching_words / len(need_words)) * 35
            )

    # ------------------------------------------------
    # 2. Preference Match — 20 points
    # ------------------------------------------------

    customer_tags = set(
        preferences.get("tags", [])
    )

    product_tags = set(
        product.get("tags", [])
    )

    if customer_tags:

        matching_tags = (
            customer_tags.intersection(product_tags)
        )

        preference_score = (
            len(matching_tags) /
            len(customer_tags)
        ) * 20

        score += preference_score

    # ------------------------------------------------
    # 3. Routine Fit — 15 points
    # ------------------------------------------------

    if (
        product["routine"]
        == preferences.get("routine")
    ):
        score += 15

    # ------------------------------------------------
    # 4. Product Relevance — 15 points
    # ------------------------------------------------

    category = preferences.get(
        "category"
    )

    if category and product["category"] == category:
        score += 15

    elif not category:
        # If no category preference was given,
        # give partial relevance.
        score += 7.5

    # ------------------------------------------------
    # 5. Previous Feedback — 10 points
    # ------------------------------------------------

    previous_feedback = preferences.get(
        "previous_feedback",
        []
    )

    if previous_feedback:

        feedback_text = " ".join(
            previous_feedback
        ).lower()

        matching_feedback = sum(
            1
            for tag in product_tags
            if tag in feedback_text
        )

        if matching_feedback > 0:
            score += min(
                10,
                matching_feedback * 5
            )

    # ------------------------------------------------
    # 6. Business Value — ONLY 5 points
    # ------------------------------------------------

    # We deliberately do NOT use price as
    # the main recommendation factor.

    if product["price"] <= 50:
        score += 5

    elif product["price"] <= 70:
        score += 2.5

    else:
        score += 0

    return round(score, 2)


def recommend_products(
    products,
    preferences,
    top_k=3
):

    scored_products = []

    for product in products:

        score = calculate_score(
            product,
            preferences
        )

        scored_products.append({
            "product": product,
            "score": score
        })

    scored_products.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scored_products[:top_k]


if __name__ == "__main__":

    products = [
        {
            "id": "MH-B01",
            "name": "Botanical Evening Cream",
            "category": "Botanical Beauty",
            "price": 45,
            "description": (
                "A fictional botanical cream "
                "for a simple evening ritual."
            ),
            "routine": "evening",
            "tags": [
                "evening",
                "simple",
                "hydration"
            ]
        },
        {
            "id": "MH-B06",
            "name": "Botanical Ritual Balm",
            "category": "Botanical Beauty",
            "price": 68,
            "description": (
                "A fictional rich balm for "
                "an advanced evening ritual."
            ),
            "routine": "evening",
            "tags": [
                "evening",
                "advanced",
                "ritual"
            ]
        }
    ]

    preferences = {
        "need": "simple evening routine",
        "routine": "evening",
        "complexity": "simple",
        "category": "Botanical Beauty",
        "tags": [
            "evening",
            "simple"
        ],
        "previous_feedback": []
    }

    results = recommend_products(
        products,
        preferences
    )

    print("\nRecommendations:\n")

    for result in results:

        product = result["product"]

        print(
            f"{product['name']} "
            f"| Score: {result['score']}"
        )