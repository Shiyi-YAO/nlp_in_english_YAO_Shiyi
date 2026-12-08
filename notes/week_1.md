# Week 1 — Ingredient Search Tests

I tested the search on 10,000 recipes and reviewed the top five results for each query.

## Query that works well — `potatoes`

I was looking for recipes that contain potatoes. All five of the top results contain potatoes. For example, *Classic Oven Roasted Potatoes* ranks third.

## Query that works poorly — `potato`

I was also looking for recipes that contain potatoes. Of the top five results, two contain potatoes and three contain sweet potatoes. The top two results are sweet potato recipes. The system retrieves them because the word `potato` also appears in the ingredient name `sweet potato`.

## Another limitation — `eggplant` and `aubergine`

Each query returns five recipes that contain eggplant, but the two result lists have no recipes in common. For example, *Aubergine and Tomato Soup* ranks third for `aubergine` and does not appear in the top five for `eggplant`. Its ingredient list uses the word `aubergine`.
