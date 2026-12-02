import pandas as pd

dataset_path = "hf://datasets/idoyaaran/mise-recipes/recipes_clean.parquet"
ds = pd.read_parquet(dataset_path)

documents = []

for recipe in ds.itertuples(index=False):
    ingredients = ", ".join(
        f"{item['quantity']} {item['name']}".strip()
        for item in recipe.ingredients
    )
    steps = " ".join(recipe.steps)
    techniques = ", ".join(recipe.techniques)
    dietary_tags = ", ".join(recipe.dietary_tags).replace("_", " ")

    document = "\n".join([
        recipe.title,
        f"Cuisine: {recipe.cuisine}",
        f"Dish type: {recipe.dish_type}",
        f"Difficulty: {recipe.difficulty}",
        f"Ingredients: {ingredients}",
        f"Steps: {steps}",
        f"Techniques: {techniques}",
        f"Dietary tags: {dietary_tags}",
        f"Total time: {recipe.time_minutes} minutes",
        f"Servings: {recipe.servings}",
    ])
    documents.append(document)

if __name__ == "__main__":
    document_count = len(documents)
    token_count = sum(len(document.split()) for document in documents)
    average_length = token_count / document_count if document_count else 0

    print(f"Loaded {document_count} documents")
    print(
        f"{document_count} documents, {token_count} tokens, "
        f"{average_length:.1f} tokens/doc on average"
    )
