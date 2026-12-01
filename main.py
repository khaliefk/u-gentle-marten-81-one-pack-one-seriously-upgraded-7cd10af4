import os

RECIPE = """SMOKY TOMATO-MISO NOODLES (1 pack)
1 pack instant noodles (85g) + seasoning sachet.
Broth: 1 tbsp tomato paste, 2 tsp white miso, 1 tsp smoked paprika, 1 tsp honey, 2 tsp lemon juice, 350ml water.
Protein: 80g tuna in oil, drained (keep 1 tsp oil).
Veg: 60g peas, 40g spinach, 2 spring onions sliced.
Egg: 1 egg beaten with 1 tbsp water.
Toppings: 1 tsp toasted sesame seeds, 1 nori sheet torn, 1/4 tsp chilli flakes.
Steps: 1) Medium heat: fry paste+paprika in oil 2 min till brick-red. 2) Add water, seasoning, miso, honey; boil. 3) High heat: noodles+peas 2 min. 4) Low heat: drizzle egg slowly, stir once, 45 sec for ribbons. 5) Off heat: spinach, tuna, lemon 30 sec. Top and serve.
Variations: A) 70g chicken + 1 tsp peanut butter at step 2. B) 1 tsp chilli oil + 30g sweetcorn, skip honey.
Tips: 1) Fried paste gives smoky depth, no extra salt. 2) Lemon last keeps acid bright. 3) Stop noodles 30 sec early; hot broth finishes them, never soggy.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
