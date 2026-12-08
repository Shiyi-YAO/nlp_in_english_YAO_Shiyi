## Week 1 — Ingredient Search Tests

I tested the search on 10,000 recipes and reviewed the top five results for each query.

### Query that works well — `potatoes`

I was looking for recipes that contain potatoes. All five of the top results contain potatoes. For example, *Classic Oven Roasted Potatoes* ranks third.

### Query that works poorly — `potato`

I was also looking for recipes that contain potatoes. Of the top five results, two contain potatoes and three contain sweet potatoes. The top two results are sweet potato recipes. The system retrieves them because the word `potato` also appears in the ingredient name `sweet potato`.

### Another limitation — `eggplant` and `aubergine`

Each query returns five recipes that contain eggplant, but the two result lists have no recipes in common. For example, *Aubergine and Tomato Soup* ranks third for `aubergine` and does not appear in the top five for `eggplant`. Its ingredient list uses the word `aubergine`.

## LLM Time Capsule

**Model:** `qwen2.5:1.5b` via Ollama

**Question**

In the "Classic Oven Roasted Potatoes" recipe from my dataset, how long should I roast the potatoes?

**Model answer**

To determine the optimal cooking time for Classic Oven Roasted Potatoes, I'll need to analyze the recipe. This is a common dish, so likely there are guidelines or specific instructions provided by the recipe creator. Generally, you can follow these steps:

1. **Check the Potatoes:** Ensure that the potatoes are cut into appropriate sizes for roasting. Typically, this could be cubes or wedges. Cut potatoes into a size that can easily fit in your oven rack.

2. **Preheat the Oven:** Set your oven to the temperature specified in the recipe, usually around 400°F (200°C) for most potatoes.

3. **Roast in the Oven:** Place the potatoes in the oven and roast for 25–30 minutes. This gives you a good base of cooking time, but you might want to check them halfway through.

4. **Check for Doneness:** Use a fork to check the potatoes. They should be tender but not mushy. If they are too tough, you can add more time to the roast, perhaps an additional 10–15 minutes. If they are not brown enough to your liking, you can increase the baking time, but remember this can also lead to too much caramelization.

5. **Seasonings:** After roasting, consider adding your desired seasonings such as butter, herbs, or a sprinkle of salt and pepper.

6. **Serve:** Once the potatoes are fully cooked and seasoned to your liking, they can be served warm as a side dish or used as a topping for a salad.

If the recipe does not provide a specific time, you can also use a food thermometer to check for doneness. A fully cooked potato will have a temperature of 212°F (100°C).

In summary, the classic oven roasted potatoes recipe doesn't specify a particular cooking time, but you can expect a good roast between 25–30 minutes for a general guideline. Adjust based on personal preference.
