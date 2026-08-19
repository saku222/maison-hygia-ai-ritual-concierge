# ai/guardrails.py


# Words/phrases that may indicate a request for
# diagnosis or medical advice.
MEDICAL_TERMS = [
    "diagnose",
    "diagnosis",
    "disease",
    "disorder",
    "treat my condition",
    "cure",
    "prescription",
    "medication",
    "medical condition"
]


def contains_medical_request(text):
    """
    Check whether the customer's request asks
    for medical diagnosis or treatment.
    """

    text = text.lower()

    for term in MEDICAL_TERMS:
        if term in text:
            return True

    return False


def validate_product(product, known_products):
    """
    Make sure the recommended product actually
    exists in our product knowledge base.
    """

    known_ids = {
        item["id"]
        for item in known_products
    }

    return product.get("id") in known_ids


def validate_recommendations(
    recommendations,
    known_products
):
    """
    Validate that all recommendations come from
    the trusted product knowledge base.
    """

    valid = []

    for recommendation in recommendations:

        product = recommendation["product"]

        if validate_product(
            product,
            known_products
        ):
            valid.append(recommendation)

    return valid


def check_response(response):
    """
    Basic safety check for generated responses.
    """

    response_lower = response.lower()

    unsafe_phrases = [
        "you have",
        "you are suffering from",
        "this will cure",
        "this treats your disease",
        "medical diagnosis"
    ]

    for phrase in unsafe_phrases:

        if phrase in response_lower:
            return False

    return True


if __name__ == "__main__":

    # -----------------------------------------
    # Test 1: Medical request
    # -----------------------------------------

    test_request = (
        "Can you diagnose my skin disease?"
    )

    if contains_medical_request(test_request):

        print(
            "⚠️ Medical request detected."
        )

    else:

        print(
            "✅ No medical request detected."
        )

    # -----------------------------------------
    # Test 2: Response safety
    # -----------------------------------------

    test_response = (
        "Here are some products for your "
        "evening ritual."
    )

    if check_response(test_response):

        print(
            "✅ Response passed guardrail."
        )

    else:

        print(
            "⚠️ Response failed guardrail."
        )