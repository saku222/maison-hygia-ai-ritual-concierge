import streamlit as st

from ai.pipeline import RitualPipeline


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Maison Hygia AI Ritual Concierge",
    page_icon="🌿",
    layout="centered"
)


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("🌿 Maison Hygia")
st.subheader("AI Ritual Concierge")

st.write(
    "Tell us what you are looking for, and our AI "
    "will create a personalized ritual based on "
    "your preferences."
)


# --------------------------------------------------
# Customer Input
# --------------------------------------------------

user_input = st.text_area(
    "What are you looking for?",
    placeholder=(
        "Example: I want a simple evening routine."
    ),
    height=120
)


# --------------------------------------------------
# Preferences
# --------------------------------------------------

st.subheader("Your Preferences")

routine = st.selectbox(
    "Preferred time",
    [
        "evening",
        "morning"
    ]
)

complexity = st.selectbox(
    "Routine complexity",
    [
        "simple",
        "moderate",
        "advanced"
    ]
)

category = st.selectbox(
    "Preferred category",
    [
        "All",
        "Botanical Beauty",
        "Ritual Nutrition"
    ]
)


# --------------------------------------------------
# Discover Ritual
# --------------------------------------------------

if st.button(
    "✨ Discover My Ritual",
    use_container_width=True
):

    if not user_input.strip():

        st.warning(
            "Please tell us what you are looking for."
        )

    else:

        # ------------------------------------------
        # Build preferences
        # ------------------------------------------

        tags = [
            routine,
            complexity
        ]

        preferences = {
            "need": user_input,
            "routine": routine,
            "complexity": complexity,
            "tags": tags,
            "previous_feedback": []
        }

        if category != "All":
            preferences["category"] = category

        # ------------------------------------------
        # Run AI pipeline
        # ------------------------------------------

        with st.spinner(
            "🌿 Creating your personalized ritual..."
        ):

            try:

                pipeline = RitualPipeline()

                result = pipeline.process(
                    user_input,
                    preferences
                )

                # ----------------------------------
                # Handle blocked request
                # ----------------------------------

                if result["status"] == "blocked":

                    st.warning(
                        result["message"]
                    )

                # ----------------------------------
                # Show recommendations
                # ----------------------------------

                else:

                    st.success(
                        "Your personalized ritual is ready!"
                    )

                    st.subheader(
                        "🌙 Your Recommended Ritual"
                    )

                    recommendations = result[
                        "recommendations"
                    ]

                    if not recommendations:

                        st.info(
                            "No suitable products were found."
                        )

                    else:

                        for index, item in enumerate(
                            recommendations,
                            start=1
                        ):

                            product = item["product"]
                            score = item["score"]

                            st.markdown(
                                f"### Step {index} — "
                                f"{product['name']}"
                            )

                            st.write(
                                f"**Category:** "
                                f"{product['category']}"
                            )

                            st.write(
                                f"**Price:** "
                                f"${product['price']}"
                            )

                            st.write(
                                f"**Why it fits:** "
                                f"{product['description']}"
                            )

                            st.caption(
                                f"Recommendation score: "
                                f"{score}/100"
                            )

                            st.divider()

                    # ----------------------------------
                    # Trust explanation
                    # ----------------------------------

                    st.subheader(
                        "🛡️ How recommendations are chosen"
                    )

                    st.write(
                        "Recommendations prioritize "
                        "customer needs, preferences, "
                        "routine fit, and product relevance. "
                        "Business value is deliberately "
                        "given only a small influence."
                    )

            except Exception as e:

                st.error(
                    "Something went wrong while "
                    "creating the ritual."
                )

                st.exception(e)