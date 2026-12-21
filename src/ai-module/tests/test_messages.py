import re
import unittest

from helpers import make_payload

import analyzer
import messages

# Примеры параметров для каждого шаблона: новый вывод без примера здесь не пройдёт test_all_templates_have_samples
SAMPLES = {
    "trend_up": {"minutes": 7, "days": 41, "r2": 0.44},
    "trend_down": {"minutes": 15, "days": 13, "r2": 0.44},
    "weekday_weak": {"weekday": 4, "pct": 84},
    "weekday_strong": {"weekday": 0, "pct": 52},
    "unstable_rhythm": {"low": 0.4, "high": 7.9},
    "habits_boost": {"pct": 217, "high": 3.7, "low": 1.2},
    "time_without_results": {},
    "peak_hours": {"start": 9, "share": 0.63, "days": 55},
    "late_work": {"share": 0.27},
    "distraction": {"share": 0.38, "per_day": 1.6},
    "frequent_switching": {"rate": 24},
    "good_balance": {"share": 0.81},
    "day_clusters": {
        "days": 43, "kinds": 2, "silhouette": 0.7, "top_days": 26, "top_h": 4.2, "other_h": 1.1,
        "reasons": [("habit_ratio", 0.9, 0.09), ("switch_rate", 2.0, 7.0)],
    },
}


class MessagesTest(unittest.TestCase):
    def test_all_templates_have_samples(self):
        for lang, templates in messages.MESSAGES.items():
            self.assertEqual(set(templates), set(SAMPLES), lang)
        for lang, reasons in messages.REASONS.items():
            self.assertEqual(set(reasons), set(analyzer._CLUSTER_FEATURES), lang)

    def test_languages_have_the_same_numbers(self):
        for name, params in SAMPLES.items():
            texts = messages.render(name, **params)
            numbers = {lang: sorted(re.findall(r"\d+(?:[.,]\d+)?", t.replace(",", "."))) for lang, t in texts.items()}
            self.assertEqual(numbers["ru"], numbers["kk"], name)
            self.assertEqual(numbers["ru"], numbers["en"], name)

    def test_each_text_is_in_its_own_language(self):
        for name, params in SAMPLES.items():
            texts = messages.render(name, **params)
            self.assertRegex(texts["kk"], "[әғқңөұүһі]", name)
            self.assertNotRegex(texts["ru"], "[әғқңөұүһі]", name)
            self.assertNotRegex(texts["en"], "[а-яё]", name)

    def test_texts_fit_the_site_limit(self):
        for name, params in SAMPLES.items():
            for text in messages.render(name, **params).values():
                self.assertLessEqual(len(text), 500, name)

    def test_analyze_returns_translations(self):
        items = analyzer.analyze(make_payload([5 - i * 0.3 for i in range(15)]))
        self.assertTrue(items)
        for item in items:
            self.assertEqual(set(item["texts"]), {"ru", "kk", "en"})
            self.assertEqual(item["text"], item["texts"]["ru"])


if __name__ == "__main__":
    unittest.main()
