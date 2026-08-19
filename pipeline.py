from ai.rag import ProductRAG
from ai.recommender import recommend_products
from ai.guardrails import (
    contains_medical_request,
    validate_recommendations
)


class RitualPipeline:

    def __init__(self):

        self.rag = ProductRAG()

    def process(self, user_request, preferences):

        # -----------------------------------------
        # 1. Safety check
        # -----------------------------------------

        if contains_medical_request(user_request):

            return {
                "status": "blocked",
                "message": (
                    "I can help with general wellness "
                    "and product discovery, but I can't "
                    "provide medical diagnosis or treatment advice."
                )
            }

        # -----------------------------------------
        # 2. Retrieve relevant products
        # -----------------------------------------

        products = self.rag.search(
            user_request,
            top_k=5
        )

        # -----------------------------------------
        # 3. Rank products
        # -----------------------------------------

        recommendations = recommend_products(
            products,
            preferences,
            top_k=3
        )

        # -----------------------------------------
        # 4. Validate recommendations
        # -----------------------------------------

        valid_recommendations = validate_recommendations(
            recommendations,
            self.rag.products
        )

        # -----------------------------------------
        # 5. Return result
        # -----------------------------------------

        return {
            "status": "success",
            "recommendations": valid_recommendations
        }


if __name__ == "__main__":

    pipeline = RitualPipeline()

    request = (
        "I want a simple evening routine."
    )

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

    result = pipeline.process(
        request,
        preferences
    )

    print("\nPipeline Result:\n")
    print(result)