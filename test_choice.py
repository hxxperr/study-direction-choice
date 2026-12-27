import unittest

from choice import PROFILES, rank


class ChoiceTests(unittest.TestCase):
    def test_scale(self):
        for weights in PROFILES.values():
            self.assertEqual(sum(weights), 10)

    def test_zero(self):
        self.assertEqual(rank([0] * 4), [])

    def test_tie(self):
        self.assertEqual([r[0] for r in rank([5] * 4)], [50] * 4)

    def test_development(self):
        self.assertEqual(rank([0, 5, 0, 0])[0][1], "Программная инженерия")

    def test_breakdown(self):
        self.assertEqual(rank([4, 5, 2, 1])[0], (
            41, "Прикладная математика", [24, 15, 2, 0]
        ))

    def test_invalid(self):
        for values in ([0], [6] * 4, [-1] * 4, [2.5] * 4):
            with self.assertRaises(ValueError):
                rank(values)
