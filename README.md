# Maison Hygia AI Ritual Concierge

## Overview

The Maison Hygia AI Ritual Concierge is a prototype for the AI & Innovation case study.

The goal is to move product discovery from traditional search-and-browse toward need-driven, AI-assisted discovery.

Instead of asking customers to search through products manually, the system allows a customer to describe what they are looking for and then retrieves relevant products, ranks them, and presents a personalized ritual.

## Problem

Traditional product discovery requires customers to search, browse, compare, and select products themselves.

The proposed approach allows customers to communicate their needs naturally and receive a relevant, explainable ritual.

## Solution

The prototype follows this flow:

Customer Need
↓
Product Retrieval
↓
Recommendation Scoring
↓
Guardrails
↓
Personalized Ritual

## Prototype Features

* Synthetic Maison Hygia product catalog
* Product retrieval using TF-IDF and cosine similarity
* Customer-first recommendation scoring
* Safety guardrails
* Streamlit user interface
* Integrated recommendation pipeline

## AI Architecture

```text
Customer
   ↓
Streamlit UI
   ↓
Intent / Need
   ↓
Product Retrieval
   ↓
Recommendation Engine
   ↓
Guardrails
   ↓
Personalized Ritual
```

## Recommendation Objective

The prototype uses a customer-first scoring objective:

| Factor              | Weight |
| ------------------- | -----: |
| Customer Need Match |    35% |
| Preference Match    |    20% |
| Routine Fit         |    15% |
| Product Relevance   |    15% |
| Previous Feedback   |    10% |
| Business Value      |     5% |

Business value is intentionally given a small weight so that expensive products are not automatically preferred simply because they may generate higher margins.

## Safety & Trust

The prototype includes basic guardrails designed to:

* Avoid medical diagnosis
* Avoid unsupported medical claims
* Recommend products from the available product knowledge base
* Reduce margin-driven recommendation bias

## Data

The product catalog used by the prototype is **synthetic data created for demonstration purposes**.

It should not be interpreted as a real Maison Hygia product catalog.

## Technology Stack

* Python
* Streamlit
* scikit-learn
* TF-IDF
* Cosine Similarity
* JSON-based product knowledge base

## Project Structure

```text
MaisonHygia-AI/
│
├── app.py
├── product_loader.py
├── requirements.txt
├── README.md
│
├── data/
│   └── products.json
│
└── ai/
    ├── rag.py
    ├── recommender.py
    ├── guardrails.py
    └── pipeline.py
```

## How to Run

Create and activate a Python virtual environment.

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

The application will open in the browser.

## Example User Request

```text
I want a simple evening routine with a focus on hydration.
```

The prototype retrieves relevant products and ranks them according to the recommendation objective.

## Current Limitations

This is a prototype rather than a production commerce system.

The current version uses synthetic product data and lightweight retrieval.

Future versions can add:

* Conversational LLM integration
* Customer memory
* Feedback-based personalization
* Production vector database
* Larger product catalog
* More comprehensive evaluation
* Analytics and A/B testing

## Future Vision

The longer-term goal is an adaptive AI Ritual Concierge that learns customer preferences from later interactions and improves future ritual recommendations while maintaining customer trust.

## Case Study

Built for the **Maison Hygia Global Talent Fellowship — AI & Innovation Case Study**.
