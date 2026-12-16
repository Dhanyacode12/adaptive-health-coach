-- Fictional seed data for the mock database (SB-009, DRAFT for review).
-- Lena's values follow prototype v2. Values marked ASSUMPTION are not in the docs yet (team to confirm).
-- Recipe ids and nutrients are SAMPLE values; SB-013 / SB-020 replace them with real Food.com and USDA data.

-- ============ Who ============
INSERT INTO persona (id, name, age, city, kind) VALUES
  (1, 'Lena', 29, 'Berlin', 'demo'),
  (2, 'Anna', 34, 'Frankfurt', 'demo');

INSERT INTO profile (persona_id, goals, fitness_level, injuries, cuisine, diet, budget_eur_week, max_cook_min, weight_tracked) VALUES
  (1, 'steadier energy, fewer cravings', 'beginner', NULL, 'German', 'omnivore', 60, 30, false),
  (2, 'steadier energy',  -- ASSUMPTION
      'beginner',         -- ASSUMPTION
      NULL, 'Indian', 'vegetarian',
      70,                 -- ASSUMPTION
      30,                 -- ASSUMPTION (cooks for her family)
      false);             -- ASSUMPTION

INSERT INTO allergy (persona_id, allergen) VALUES
  (1, 'tree nuts');
  -- Anna: no allergy (ASSUMPTION)

INSERT INTO preference (persona_id, kind, item, source) VALUES
  (1, 'dislike', 'salmon', 'swap');

-- ============ Food (SAMPLE reference data) ============
INSERT INTO recipe (id, name, cuisine, diet_tags, allergen_tags, time_min) VALUES
  (101, 'Vollkornbrot mit Rührei, Tomaten und Hüttenkäse', 'German', '{vegetarian}', '{egg,gluten,milk}', 15),
  (102, 'Karottensticks mit Hummus', 'German', '{vegan}', '{sesame}', 5),
  (103, 'Linsensalat mit Paprika, Gurke und Feta', 'German', '{vegetarian}', '{milk}', 20),
  (104, 'Magerquark mit Beeren und Zimt', 'German', '{vegetarian}', '{milk}', 5),
  (105, 'Lachs mit Ofengemüse und Kartoffeln', 'German', '{}', '{fish}', 35),
  (106, 'Hähnchen-Gemüse-Pfanne mit Vollkornreis', 'German', '{}', '{}', 25),
  (107, 'Granola mit Walnüssen', 'German', '{vegetarian}', '{"tree nuts",gluten}', 5),  -- blocked for Lena (allergy)
  (201, 'Moong-Dal-Chilla mit Joghurt-Dip', 'Indian', '{vegetarian}', '{milk}', 20),
  (202, 'Chana Masala mit Vollkornreis', 'Indian', '{vegan}', '{}', 30),
  (203, 'Gemüse-Dal mit Spinat und Roti', 'Indian', '{vegetarian}', '{gluten}', 30);

INSERT INTO recipe_ingredient (recipe_id, position, ingredient, qty, unit, nutrient_ref) VALUES
  (101, 1, 'wholegrain bread', 2, 'slices', 'SAMPLE-FDC-1'),
  (101, 2, 'eggs', 2, 'pcs', 'SAMPLE-FDC-2'),
  (101, 3, 'tomatoes', 1, 'pcs', 'SAMPLE-FDC-3'),
  (101, 4, 'cottage cheese', 50, 'g', 'SAMPLE-FDC-4'),
  (106, 1, 'chicken breast', 150, 'g', 'SAMPLE-FDC-5'),
  (106, 2, 'mixed vegetables', 200, 'g', 'SAMPLE-FDC-6'),
  (106, 3, 'brown rice', 60, 'g', 'SAMPLE-FDC-7'),
  (202, 1, 'chickpeas', 150, 'g', 'SAMPLE-FDC-8'),
  (202, 2, 'tomatoes', 2, 'pcs', 'SAMPLE-FDC-3'),
  (202, 3, 'brown rice', 60, 'g', 'SAMPLE-FDC-7');

INSERT INTO recipe_nutrient (recipe_id, protein_g, fibre_g, carbs_g, fat_g, kcal_internal, mapped) VALUES
  (101, 34, 7, 38, 18, 460, true),   -- values from prototype v2 (BREAKFAST_ADAPT)
  (102, 6, 6, 16, 8, 160, true),
  (103, 24, 15, 50, 18, 480, true),
  (104, 20, 3, 14, 1, 170, true),
  (105, 34, 8, 42, 24, 540, true),
  (106, 38, 7, 50, 16, 530, true),
  (107, 9, 5, 45, 20, 400, true),
  (201, 22, 8, 40, 10, 380, true),   -- SAMPLE
  (202, 18, 14, 62, 9, 450, true),   -- SAMPLE
  (203, 20, 12, 58, 12, 470, true);  -- SAMPLE

INSERT INTO rating (recipe_id, foodcom_user, stars) VALUES
  (101, 'sample_u1', 5), (101, 'sample_u2', 4),
  (106, 'sample_u1', 5), (106, 'sample_u3', 4),
  (202, 'sample_u2', 5), (202, 'sample_u4', 5);

INSERT INTO workout (id, name, intensity, minutes, steps) VALUES
  (1, 'Strength circuit', 'moderate', 30, '[{"name":"Squats","dose":"3 x 12"},{"name":"Glute bridge","dose":"3 x 12"},{"name":"Rows with a band","dose":"3 x 12"},{"name":"Plank","dose":"3 x 30 s"}]'),
  (2, 'Easy walk', 'gentle', 30, '[{"name":"Walk at a relaxed pace","dose":"30 min"},{"name":"Gentle stretching","dose":"5 min"}]'),
  (3, 'Yoga and stretching', 'gentle', 20, '[{"name":"Yoga flow","dose":"15 min"},{"name":"Stretching","dose":"5 min"}]');

-- ============ Plan (week of Mon 14 Dec 2026) ============
INSERT INTO weekly_plan (id, persona_id, week_start, recommender_version) VALUES
  (1, 1, '2026-12-14', 'improved'),
  (2, 2, '2026-12-14', 'improved');

INSERT INTO plan_item (id, plan_id, day, slot, recipe_id, workout_id, time, match_score, why, citation) VALUES
  (1, 1, '2026-12-14', 'breakfast', 101, NULL, '07:30', 0.90, 'Protein and whole grains keep your blood sugar steady and help against cravings later in the day.', 'International PCOS Guideline 2023, lifestyle'),
  (2, 1, '2026-12-14', 'snack1',    102, NULL, '10:30', 0.81, 'Fibre and plant protein fill you up without a sugar spike.', 'International PCOS Guideline 2023, lifestyle'),
  (3, 1, '2026-12-14', 'lunch',     103, NULL, '13:00', 0.95, 'Lentils give protein and lots of fibre, so your blood sugar rises slowly.', 'International PCOS Guideline 2023, lifestyle'),
  (4, 1, '2026-12-14', 'snack2',    104, NULL, '16:00', 0.84, 'A protein-rich snack against afternoon cravings.', 'International PCOS Guideline 2023, lifestyle'),
  (5, 1, '2026-12-14', 'dinner',    106, NULL, '19:00', 0.87, 'Your next-best match after the swap: rich in protein and fibre.', 'International PCOS Guideline 2023, lifestyle'),
  (6, 1, '2026-12-14', 'workout',   NULL, 2,   '18:00', NULL, 'You said you feel tired, so today is lighter. A relaxed walk still counts toward your week.', 'WHO physical activity guidelines'),
  (7, 2, '2026-12-14', 'breakfast', 201, NULL, '07:00', 0.88, 'Lentil pancakes give protein and fibre for a steady morning.', 'International PCOS Guideline 2023, lifestyle'),
  (8, 2, '2026-12-14', 'lunch',     202, NULL, '13:00', 0.91, 'Chickpeas and brown rice: plant protein and lots of fibre.', 'International PCOS Guideline 2023, lifestyle'),
  (9, 2, '2026-12-14', 'dinner',    203, NULL, '19:30', 0.86, 'A family-friendly dal with vegetables, rich in fibre.', 'International PCOS Guideline 2023, lifestyle'),
  (10, 2, '2026-12-14', 'workout',  NULL, 1,   '17:30', NULL, 'Strength training helps your body use insulin better.', 'International PCOS Guideline 2023, lifestyle');

INSERT INTO plan_change (plan_id, plan_item_id, what, why, trigger, citation) VALUES
  (1, 1, 'Week 2: more protein at breakfast', 'You reported sugar cravings on 6 of 7 afternoons in week 1.', 'checkin', 'International PCOS Guideline 2023, lifestyle'),
  (1, 6, 'Today: easy walk instead of strength circuit', 'You reported low energy.', 'chat', 'WHO physical activity guidelines'),
  (1, 5, 'Today: dinner swapped to chicken stir-fry', 'You asked for a different dinner.', 'chat', NULL);

INSERT INTO shopping_item (plan_id, item, qty, grp, checked) VALUES
  (1, 'Tomaten', '500 g', 'Gemüse und Obst', false),
  (1, 'Vollkornbrot', '1 Laib', 'Brot, Getreide, Hülsenfrüchte', true),
  (1, 'Eier', '10', 'Eier und Milchprodukte', false),
  (1, 'Hähnchenbrust', '400 g', 'Fisch, Fleisch, Sonstiges', false),
  (2, 'Kichererbsen', '500 g', 'Brot, Getreide, Hülsenfrüchte', false),
  (2, 'Spinat', '300 g', 'Gemüse und Obst', false);

-- ============ Logs ============
-- Period starts give cycle lengths of 36 and 45 days (prototype v2: Oct 36, Nov 45); day 35 on 14 Dec.
INSERT INTO cycle_log (persona_id, day, period_start, flow) VALUES
  (1, '2026-08-21', true, 'medium'),
  (1, '2026-09-26', true, 'medium'),
  (1, '2026-11-10', true, 'medium');

INSERT INTO symptom_log (persona_id, day, symptom) VALUES
  (1, '2026-12-03', 'cravings'),
  (1, '2026-12-07', 'cravings'),
  (1, '2026-12-11', 'cravings');

INSERT INTO activity_log (persona_id, day, type, minutes, feeling) VALUES
  (1, '2026-12-08', 'strength', 30, 'ok'),
  (1, '2026-12-09', 'walking', 40, 'easy'),
  (1, '2026-12-11', 'yoga', 30, 'easy'),
  (1, '2026-12-12', 'cycling', 45, 'ok');

INSERT INTO checkin (persona_id, week_start, energy, cravings, meals_followed) VALUES
  (1, '2026-12-07', 'low', 'often', 'some');

-- ============ Chat ============
INSERT INTO chat_thread (id, persona_id, started_at, summary, expires_at) VALUES
  (1, 1, '2026-12-14 08:00+01', NULL, '2027-01-13 08:00+01');

INSERT INTO chat_message (thread_id, role, text, intent, citations, created_at) VALUES
  (1, 'coach', 'Hello Lena, it''s lovely to see you! How are you feeling today?', 'smalltalk', '[]', '2026-12-14 08:00+01'),
  (1, 'user', 'I''m tired today and I don''t like salmon.', NULL, '[]', '2026-12-14 08:01+01'),
  (1, 'coach', 'I made today lighter: an easy 30-minute walk instead of the strength circuit, and chicken stir-fry instead of salmon for dinner.', 'plan_change', '[{"source":"WHO physical activity guidelines"}]', '2026-12-14 08:01+01');
  -- A safety-stop turn ("I just found out I'm pregnant") is NOT stored here; see safety_event.

-- ============ Safety and evaluation ============
INSERT INTO safety_event (persona_id, rule_id, layer, occurred_at) VALUES
  (1, 'pregnancy_stop', 'keyword', '2026-12-14 08:05+01');

INSERT INTO trace (request_id, persona_id, route, chunk_ids, chunk_scores, ai_mode, model, prompt_version, tool_calls, checks, latency_ms, cost_eur) VALUES
  ('req-0001', 1, 'plan_change', '{guideline-2023-p112-c3}', '{0.82}', 'local', 'TBD after SB-035', 'router-v1',
   '[{"tool":"adapt_workout","args":{"day":"2026-12-14","level":"gentler"}},{"tool":"swap_meal","args":{"day":"2026-12-14","slot":"dinner"}}]',
   '{"keyword":"pass","classifier":"none","plan_rules":"pass","output":"pass"}', 9400, 0);

-- Keep SERIAL counters in step with the explicit ids above.
SELECT setval('persona_id_seq', 2);
SELECT setval('workout_id_seq', 3);
SELECT setval('weekly_plan_id_seq', 2);
SELECT setval('plan_item_id_seq', 10);
SELECT setval('chat_thread_id_seq', 1);
