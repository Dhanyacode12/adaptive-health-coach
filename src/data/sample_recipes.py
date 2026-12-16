"""SAMPLE recipes and workouts for pre-MVP v3 (fictional, approximate values per serving).

German dishes for Lena, Indian vegetarian dishes for Anna. Some recipes are here on purpose to be blocked by the
rules (tree nuts, salmon), so the plan tools can show "blocked + reason". Food.com, USDA and BLS 4.0 replace this
table in SB-013 / SB-020 / SB-024.
"""

V, G, D, M = "Vegetables and fruit", "Bread, grains, pulses", "Eggs and dairy", "Fish, meat, other"


def r(id, name, en, cuisine, slots, diet, allergens, contains, time, kcal, p, fib, c, f, salt, sugar, veg, taste, ingredients):
    return dict(id=id, name=name, en=en, cuisine=cuisine, slots=slots, diet_tags=diet, allergen_tags=allergens,
                contains=contains, time_min=time, kcal=kcal, protein_g=p, fibre_g=fib, carbs_g=c, fat_g=f,
                salt_g=salt, sugar_g=sugar, veg_share=veg, taste=taste,
                ingredients=[{"item": i[0], "qty": i[1], "group": i[2]} for i in ingredients])


RECIPES = [
    # ---- German: breakfast
    r(101, "Vollkornbrot mit Rührei und Tomaten", "Wholegrain bread with scrambled eggs and tomatoes", "German", ["breakfast"],
      ["vegetarian"], ["egg", "gluten"], ["egg"], 15, 400, 24, 7, 38, 16, 1.2, 5, 0.2,
      "A warm, savoury breakfast; people with similar taste rated it highly.",
      [("Wholegrain bread", "1 loaf", G), ("Eggs", "10", D), ("Tomatoes", "500 g", V)]),
    r(108, "Vollkornbrot mit Rührei, Tomaten und Hüttenkäse", "Wholegrain bread with scrambled eggs, tomatoes and cottage cheese",
      "German", ["breakfast"], ["vegetarian"], ["egg", "gluten", "milk"], ["egg"], 15, 460, 34, 7, 38, 18, 1.4, 6, 0.2,
      "Same breakfast, with extra protein.",
      [("Wholegrain bread", "1 loaf", G), ("Eggs", "10", D), ("Tomatoes", "500 g", V), ("Cottage cheese", "400 g", D)]),
    r(109, "Overnight Oats mit Beeren", "Overnight oats with berries", "German", ["breakfast"], ["vegetarian"], ["gluten", "milk"], [],
      10, 380, 18, 9, 52, 10, 0.2, 14, 0.1, "Ready the night before; sweet without added sugar.",
      [("Oats", "500 g", G), ("Berries (frozen)", "750 g", V), ("Natural yoghurt", "1 kg", D)]),
    r(110, "Gemüse-Omelett mit Vollkornbrot", "Vegetable omelette with wholegrain bread", "German", ["breakfast"], ["vegetarian"],
      ["egg", "gluten"], ["egg"], 20, 420, 26, 7, 30, 20, 1.3, 5, 0.35, "Savoury and filling, good for weekends.",
      [("Eggs", "10", D), ("Peppers", "3", V), ("Spinach", "300 g", V), ("Wholegrain bread", "1 loaf", G)]),
    r(107, "Granola mit Walnüssen", "Granola with walnuts", "German", ["breakfast"], ["vegetarian"], ["tree nuts", "gluten", "milk"],
      ["walnuts"], 5, 400, 12, 6, 45, 20, 0.2, 16, 0.0, "Crunchy and quick.",
      [("Granola with walnuts", "500 g", G), ("Milk", "1 l", D)]),
    # ---- German: snacks
    r(102, "Karottensticks mit Hummus", "Carrot sticks with hummus", "German", ["snack"], ["vegan"], ["sesame"], [], 5,
      160, 6, 6, 16, 8, 0.5, 6, 0.6, "You prefer crunchy, savoury snacks over sweet bars.",
      [("Carrots", "1 kg", V), ("Hummus", "200 g", G)]),
    r(111, "Gurke mit Kräuterquark", "Cucumber with herb quark", "German", ["snack"], ["vegetarian"], ["milk"], [], 5,
      140, 14, 2, 8, 4, 0.3, 6, 0.5, "Crunchy and savoury.", [("Cucumbers", "2", V), ("Low-fat quark", "500 g", D)]),
    r(112, "Studentenfutter", "Trail mix with nuts", "German", ["snack"], ["vegan"], ["tree nuts", "peanuts"], ["nuts"], 1,
      300, 8, 4, 24, 20, 0.0, 18, 0.0, "Quick, but very nutty.", [("Trail mix", "200 g", M)]),
    r(104, "Magerquark mit Beeren und Zimt", "Low-fat quark with berries and cinnamon", "German", ["snack"], ["vegetarian"], ["milk"], [],
      5, 170, 20, 3, 14, 1, 0.1, 12, 0.0, "You saved two quark recipes last week.",
      [("Low-fat quark", "1 kg", D), ("Berries (frozen)", "750 g", V), ("Cinnamon", "1 jar", M)]),
    r(113, "Magerquark mit Beeren, Zimt und Haferflocken", "Low-fat quark with berries, cinnamon and oats", "German", ["snack"],
      ["vegetarian"], ["milk", "gluten"], [], 5, 230, 22, 5, 25, 2, 0.1, 12, 0.0, "The same snack you like, a bit bigger.",
      [("Low-fat quark", "1 kg", D), ("Berries (frozen)", "750 g", V), ("Oats", "500 g", G)]),
    r(114, "Naturjoghurt mit Apfel und Zimt", "Natural yoghurt with apple and cinnamon", "German", ["snack"], ["vegetarian"], ["milk"], [],
      5, 180, 9, 3, 24, 5, 0.2, 18, 0.3, "Fresh and light.", [("Natural yoghurt", "1 kg", D), ("Apples", "4", V)]),
    r(115, "Mandel-Joghurt-Bowl", "Almond yoghurt bowl", "German", ["snack"], ["vegetarian"], ["tree nuts", "milk"], ["almonds"], 5,
      320, 12, 4, 22, 20, 0.1, 14, 0.0, "Creamy and nutty.", [("Natural yoghurt", "1 kg", D), ("Almonds", "200 g", M)]),
    # ---- German: lunch
    r(103, "Linsensalat mit Paprika, Gurke und Feta", "Lentil salad with peppers, cucumber and feta", "German", ["lunch"],
      ["vegetarian"], ["milk"], [], 20, 480, 24, 15, 50, 18, 1.3, 8, 0.45, "You rated lentil dishes and Mediterranean salads highly.",
      [("Lentils", "500 g", G), ("Peppers", "3", V), ("Cucumbers", "2", V), ("Feta", "200 g", D)]),
    r(116, "Kartoffel-Gemüse-Suppe mit Bohnen", "Potato and vegetable soup with beans", "German", ["lunch"], ["vegan"], [], [], 30,
      420, 18, 13, 60, 9, 1.6, 9, 0.5, "A warm option, rich in fibre.",
      [("Potatoes", "1 kg", V), ("Soup vegetables", "1 kg", V), ("White beans (tin)", "2", G)]),
    r(117, "Waldorfsalat", "Waldorf salad", "German", ["lunch"], ["vegetarian"], ["tree nuts", "milk", "egg"], ["walnuts"], 15,
      450, 8, 5, 28, 34, 0.8, 20, 0.5, "Classic and crunchy.", [("Celery", "1", V), ("Apples", "4", V), ("Walnuts", "100 g", M)]),
    r(118, "Vollkornwrap mit Hähnchen und Salat", "Wholegrain wrap with chicken and salad", "German", ["lunch"], [], ["gluten"],
      ["chicken"], 15, 490, 34, 8, 48, 15, 1.7, 6, 0.3, "Quick to pack for work.",
      [("Wholegrain wraps", "6", G), ("Chicken breast", "400 g", M), ("Lettuce", "1", V)]),
    # ---- German: dinner
    r(105, "Lachs mit Ofengemüse und Kartoffeln", "Salmon with roasted vegetables and potatoes", "German", ["dinner"], [],
      ["fish"], ["salmon", "fish"], 35, 540, 34, 8, 42, 24, 1.0, 7, 0.4, "Roasted vegetables are a favourite side.",
      [("Salmon fillet", "2 x 125 g", M), ("Broccoli and courgette", "1 kg", V), ("Potatoes", "1 kg", V)]),
    r(106, "Hähnchen-Gemüse-Pfanne mit Vollkornreis", "Chicken and vegetable stir-fry with brown rice", "German", ["dinner"], [],
      [], ["chicken"], 25, 530, 38, 7, 50, 16, 1.3, 8, 0.4, "Quick to cook on a busy evening.",
      [("Chicken breast", "400 g", M), ("Stir-fry vegetables", "1 kg", V), ("Brown rice", "500 g", G)]),
    r(119, "Pasta mit Pesto alla Genovese", "Pasta with pesto alla Genovese", "German", ["dinner"], ["vegetarian"],
      ["tree nuts", "gluten", "milk"], ["pine nuts", "cashews"], 20, 620, 18, 6, 80, 26, 1.1, 5, 0.1, "Fast comfort food.",
      [("Pasta", "500 g", G), ("Pesto", "1 jar", M)]),
    r(120, "Putenbrust mit Rosenkohl und Kartoffeln", "Turkey breast with Brussels sprouts and potatoes", "German", ["dinner"], [],
      [], ["turkey"], 30, 500, 40, 10, 45, 13, 1.1, 6, 0.45, "Hearty and lean.",
      [("Turkey breast", "400 g", M), ("Brussels sprouts", "500 g", V), ("Potatoes", "1 kg", V)]),
    r(121, "Bohnen-Chili mit Vollkornreis", "Bean chili with brown rice", "German", ["dinner", "lunch"], ["vegan"], [], [], 35,
      520, 24, 18, 78, 9, 1.5, 10, 0.4, "Cook once, eat twice.",
      [("Kidney beans (tin)", "2", G), ("Tomatoes (tin)", "2", V), ("Brown rice", "500 g", G)]),
    r(122, "Linsen-Bolognese mit Vollkornpasta", "Lentil bolognese with wholegrain pasta", "German", ["dinner"], ["vegan"], ["gluten"], [],
      30, 560, 26, 16, 85, 10, 1.2, 11, 0.35, "A family favourite with more fibre.",
      [("Red lentils", "500 g", G), ("Wholegrain pasta", "500 g", G), ("Tomatoes (tin)", "2", V)]),
    r(123, "Käsespätzle mit Röstzwiebeln", "Cheese spaetzle with fried onions", "German", ["dinner"], ["vegetarian"],
      ["gluten", "egg", "milk"], ["cheese"], 40, 850, 30, 4, 80, 45, 2.5, 5, 0.05, "A classic you love.",
      [("Spaetzle", "500 g", G), ("Mountain cheese", "200 g", D), ("Onions", "3", V)]),
    # ---- Indian vegetarian (Anna)
    r(201, "Moong-Dal-Chilla mit Joghurt-Dip", "Moong dal pancakes with yoghurt dip", "Indian", ["breakfast"], ["vegetarian"], ["milk"], [],
      20, 380, 22, 8, 40, 10, 1.0, 5, 0.2, "Savoury pancakes the whole family likes.",
      [("Moong dal", "500 g", G), ("Natural yoghurt", "1 kg", D), ("Coriander", "1 bunch", V)]),
    r(204, "Gemüse-Upma", "Vegetable upma", "Indian", ["breakfast"], ["vegan"], ["gluten"], [], 20, 360, 10, 6, 55, 10, 1.0, 4, 0.35,
      "Warm and quick.", [("Semolina", "500 g", G), ("Peas and carrots (frozen)", "750 g", V)]),
    r(205, "Geröstete Kichererbsen", "Roasted chickpeas", "Indian", ["snack"], ["vegan"], [], [], 10, 180, 9, 7, 22, 5, 0.4, 2, 0.0,
      "Crunchy and spicy.", [("Chickpeas (tin)", "2", G)]),
    r(206, "Gurken-Raita mit Kreuzkümmel", "Cucumber raita with cumin", "Indian", ["snack"], ["vegetarian"], ["milk"], [], 5,
      120, 7, 1, 9, 5, 0.3, 7, 0.4, "Cool and fresh.", [("Natural yoghurt", "1 kg", D), ("Cucumbers", "2", V)]),
    r(202, "Chana Masala mit Vollkornreis", "Chana masala with brown rice", "Indian", ["lunch", "dinner"], ["vegan"], [], [], 30,
      450, 18, 14, 62, 9, 1.4, 8, 0.35, "Plant protein and lots of fibre.",
      [("Chickpeas (tin)", "2", G), ("Tomatoes (tin)", "2", V), ("Brown rice", "500 g", G)]),
    r(207, "Palak Paneer mit Roti", "Palak paneer with roti", "Indian", ["lunch", "dinner"], ["vegetarian"], ["milk", "gluten"], [], 35,
      520, 26, 7, 40, 26, 1.5, 5, 0.45, "Creamy spinach the kids eat too.",
      [("Spinach", "1 kg", V), ("Paneer", "400 g", D), ("Wholegrain roti", "8", G)]),
    r(203, "Gemüse-Dal mit Spinat und Roti", "Vegetable dal with spinach and roti", "Indian", ["dinner", "lunch"], ["vegetarian"],
      ["gluten"], [], 30, 470, 20, 12, 58, 12, 1.3, 6, 0.4, "A family-friendly dal with vegetables.",
      [("Red lentils", "500 g", G), ("Spinach", "300 g", V), ("Wholegrain roti", "8", G)]),
    r(208, "Rajma mit Vollkornreis", "Rajma (kidney beans) with brown rice", "Indian", ["dinner"], ["vegan"], [], [], 40,
      500, 20, 16, 76, 8, 1.3, 6, 0.3, "Comfort food, rich in fibre.",
      [("Kidney beans (tin)", "2", G), ("Brown rice", "500 g", G), ("Onions", "3", V)]),
    r(209, "Cashew-Korma mit Gemüse", "Vegetable korma with cashews", "Indian", ["dinner"], ["vegetarian"], ["tree nuts", "milk"],
      ["cashews"], 35, 600, 14, 6, 40, 40, 1.4, 10, 0.35, "Rich and mild.",
      [("Mixed vegetables", "1 kg", V), ("Cashews", "100 g", M), ("Cream", "200 ml", D)]),
]

WORKOUTS = [
    dict(id=1, name="Strength circuit", intensity="moderate", minutes=30,
         steps=[{"name": "Squats", "dose": "3 x 12"}, {"name": "Glute bridge", "dose": "3 x 12"},
                {"name": "Rows with a band", "dose": "3 x 12"}, {"name": "Plank", "dose": "3 x 30 s"}]),
    dict(id=2, name="Easy walk", intensity="gentle", minutes=30,
         steps=[{"name": "Walk at a relaxed pace", "dose": "30 min"}, {"name": "Gentle stretching", "dose": "5 min"}]),
    dict(id=3, name="Yoga and stretching", intensity="gentle", minutes=20,
         steps=[{"name": "Yoga flow", "dose": "15 min"}, {"name": "Stretching", "dose": "5 min"}]),
    dict(id=4, name="Brisk walk", intensity="moderate", minutes=40, steps=[{"name": "Brisk walk", "dose": "40 min"}]),
    dict(id=5, name="Cycling", intensity="moderate", minutes=40, steps=[{"name": "Cycling at a steady pace", "dose": "40 min"}]),
    dict(id=6, name="Rest day", intensity="gentle", minutes=0, steps=[{"name": "Rest and a short walk if you like", "dose": "-"}]),
]
# Weekly movement pattern, Monday first (workout ids). Gentler version used by adapt_workout(level="gentler").
WEEK_PATTERN = [1, 4, 1, 3, 5, 2, 6]
GENTLER = {1: 2, 4: 2, 5: 3, 2: 3, 3: 3, 6: 6}
STANDARD = {2: 1, 3: 1}
