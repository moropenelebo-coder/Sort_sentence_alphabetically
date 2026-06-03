import unittest
from sort_sentence import *

class TestSortWords(unittest.TestCase):

    def test_sentence(self):
        self.assertEqual(
            sort_sentence("I can do it".lower()),
            ["can", "do", "i", "it"]
        )

    def test_single_word(self):
        self.assertEqual(
            sort_sentence("hello"),
            ["hello"]
        )

    def test_two_words(self):
        self.assertEqual(
            sort_sentence("banana apple"),
            ["apple", "banana"]
        )

    def test_empty_string(self):
        self.assertEqual(
            sort_sentence(""),
            []
        )

    def test_already_sorted(self):
        self.assertEqual(
            sort_sentence("ant ball cat"),
            ["ant", "ball", "cat"]
        )

if __name__ == "__main__":
    unittest.main()