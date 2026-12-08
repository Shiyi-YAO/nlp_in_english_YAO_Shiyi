# Project Title

This project helps users find recipes that they want

## Corpus
- Source: [Mise-recipes + https://huggingface.co/datasets/idoyaaran/mise-recipes]
- Size: 10,000 recipes, 1,250 per cuisine (perfectly balanced)
- Why I chose it: The dataset is well organized and easy to use.

## Setup

Activate your Python virtual environment and install the dependencies:
```
python -m pip install -r requirements.txt
```

## Week 1 Progress
- I set up my local project repository and created a `.gitignore` file
- I installed the required Python packages and saved them in `requirements.txt`.
- I chose Mise Recipes because it includes ingredient lists and dish type labels.
- I create a `load_corpus.py` to load the corpus and print the number of recipes, the total number of tokens, and the average recipe length.
- I built a search baseline in `baseline_search.py` that ranks recipes by ingredient names and displays their ingredients and cooking steps.
First try : 
```
python baseline_search.py "potatoes garlic rosemary" 
```
- I tested the baseline with `potato`, `potatoes`, `eggplant`, and `aubergine` and saved the results in `notes/week_1.md`. One issue was that searching for `potato` returned three sweet potato recipes among the top five results.
- I installed Ollama and tested the local `qwen2.5:1.5b` model from Python with `llm_check.py`. I also saved a question about the roasting time in *Classic Oven Roasted Potatoes* and the model's answer in `notes/week_1.md` to compare with the RAG answer in Week 5.
