# Food.com data check

## 1. Recipes (RAW_recipes.csv)
- Rows: 231,637 recipes, 231,637 unique ids
- Duplicate ids: 0
- Missing values: name 1, description 4,979

### Nutrition per serving
- Calories: median 313, 90% of recipes below 844
- Calories = 0: 53 recipes (0.0%)
- Calories > 3,000 per serving (likely errors): 3,151 (1.4%)
- Salt: median 0.8 g per serving (assumes sodium DV = 2400 mg)
- Salt > 5 g per serving (a whole day's limit): 13,381 (5.8%)

### Cooking time
- Median 40 min; 0 minutes: 1,094; over 1 day: 2,000

### Cuisines (by tag)
- indian: 2,708 recipes (1.2%)
- german: 1,377 recipes (0.6%)
- turkish: 286 recipes (0.1%)
- italian: 7,410 recipes (3.2%)
- mexican: 6,694 recipes (2.9%)
- chinese: 2,008 recipes (0.9%)
- greek: 2,391 recipes (1.0%)
- middle-eastern: 2,067 recipes (0.9%)
- african: 2,851 recipes (1.2%)

### Diet tags
- vegetarian: 35,651 (15.4%)
- vegan: 10,012 (4.3%)
- low-sodium: 43,349 (18.7%)
- low-calorie: 36,429 (15.7%)
- low-carb: 42,189 (18.2%)
- diabetic: 6,458 (2.8%)
- healthy: 40,340 (17.4%)
- high-protein: 7,209 (3.1%)
- Contain nuts (ingredient words): 35,914 (15.5%)

## 2. Ratings (RAW_interactions.csv)
- Rows: 1,132,367 interactions from 226,570 users on 231,637 recipes
- Date range: 2000-01-25 to 2018-12-20
- Duplicate (user, recipe) pairs: 0
- Ratings pointing to unknown recipes: 0
- Rating distribution:
  - 0 stars: 60,847 (5.4%)
  - 1 stars: 12,818 (1.1%)
  - 2 stars: 14,123 (1.2%)
  - 3 stars: 40,855 (3.6%)
  - 4 stars: 187,360 (16.5%)
  - 5 stars: 816,364 (72.1%)
  - Note: 0 means a review without a star rating, not a bad rating.
- Ratings per user: median 1; users with only 1 rating: 73.4%
- Users with 5+ ratings (usable for personal recommendations): 23,086
- Ratings per recipe: median 2; recipes with only 1 rating: 39.7%
- Sparsity: 99.9978% of all user-recipe pairs are empty

## 3. What this means for us
- Usable star ratings (rating > 0): 1,071,520
- Average star rating: 4.66. Ratings are very positive, so 'liked' must be defined carefully (for example 5 stars = liked).
- Few ratings per user: a recommender must also use recipe content (tags, ingredients), not only user history.
- Nutrition is per serving and in %DV: we convert it and must remove impossible values before the safety rules use it.
- German and Indian recipes are a small share: fairness across cuisines must be tested.

Saved: data/processed/recipes.parquet (231,637 rows), data/processed/ratings.parquet (1,071,520 rows)
