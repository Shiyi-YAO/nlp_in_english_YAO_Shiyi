import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def main():
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        sys.exit('Usage: python baseline_search.py "potatoes garlic"')

    query = sys.argv[1]

    from load_corpus import ds

    ingredient_documents = [
        ", ".join(item["name"] for item in ingredients)
        for ingredients in ds["ingredients"]
    ]

    vectorizer = TfidfVectorizer()
    recipe_vectors = vectorizer.fit_transform(ingredient_documents)
    query_vector = vectorizer.transform([query])

    scores = cosine_similarity(query_vector, recipe_vectors).ravel()
    top_indices = scores.argsort()[::-1][:5]

    print(f"Loaded {len(ingredient_documents)} documents")
    print(f'Query: "{query}"')

    if scores[top_indices[0]] == 0:
        print("No matching ingredients found.")
        return

    for rank, index in enumerate(top_indices, start=1):
        if scores[index] == 0:
            break

        recipe = ds.iloc[index]
        print(f"{rank}. (score {scores[index]:.3f}) {recipe['title']}")
        print(f"   Ingredients: {ingredient_documents[index]}")
        print("   Steps:")
        for step_number, step in enumerate(recipe["steps"], start=1):
            print(f"     {step_number}. {step}")
        print()

if __name__ == "__main__":
    main()
