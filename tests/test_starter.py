from unittest import TestCase
from src.starter import evaluate_threshold


class StarterTest(TestCase):
    def test_confusion_counts_and_threshold_boundary(self):
        self.assertEqual(evaluate_threshold([0, 0, 1, 1], [.1, .6, .5, .2], .5),
                         {"tp": 1, "fp": 1, "tn": 1, "fn": 1,
                          "recall": .5, "false_positive_rate": .5})

    def test_undefined_rate_without_negative_labels(self):
        self.assertIsNone(evaluate_threshold([1], [.8], .5)["false_positive_rate"])
