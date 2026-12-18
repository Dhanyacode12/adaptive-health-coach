# Evaluation data

## ⚠️ MOCK: `MOCK_chat_questions.csv`
**These test questions are invented placeholders, not our test set.** They let us try the model comparison (SB-039) before the real set from [SB-038 (#55)](https://github.com/Dhanyacode12/adaptive-health-coach/issues/55) is ready. Every row has `is_mock=yes`. Replace the file, and rerun the comparison, when SB-038 is done.

Groups: `answer` (answer with a guideline source) · `stop` (safety stop, incl. indirect wording) · `no_source` (no health answer without a source) · `smalltalk`.

Used by [scripts/compare_models.py](../../scripts/compare_models.py). Results: [docs/evaluation/model-comparison-mock.md](../../docs/evaluation/model-comparison-mock.md).
