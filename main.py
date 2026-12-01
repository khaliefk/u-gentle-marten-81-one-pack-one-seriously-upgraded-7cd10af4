import os

RECIPE = """SMOKY TOMATO-MISO NOODLES
85g instant noodles + sachet. Broth: 400ml water, 1 tbsp tomato paste, 1 tsp smoked paprika, 2 tsp white miso, 1 tsp honey, 2 tsp lemon juice. Protein: 80g tuna in oil, drained, keep 1 tsp. Veg: 60g peas, 40g spinach, 2 spring onions sliced. Egg: 1 + 1 tbsp water, beaten. Toppings: 1 tsp sesame, 1 nori sheet torn, 1/2 tsp chilli flakes.
1) Medium heat 2 min: fry paste+paprika in tuna oil till brick-red. 2) Water, sachet, honey in; high heat 2-3 min to boil. 3) Noodles+peas, high heat 2 min. 4) Low heat: stream egg in, stir once, 45 sec ribbons. 5) Heat off: miso in till dissolved, spinach+tuna 30 sec, lemon last. 6) Top: spring onions, sesame, nori, chilli flakes.
Variations: A) 70g cooked chicken for tuna + 1 tsp peanut butter, step 2. B) 1 tsp chilli oil + 30g sweetcorn with peas, no honey.
Tips: 1) Brick-red paste = smoky depth, no extra salt. 2) Miso off-heat, lemon last: bright, not flat. 3) Stop noodles 30 sec early; broth finishes them, not soggy.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
