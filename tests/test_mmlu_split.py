"""Run from the repository root: python -m unittest tests.test_mmlu_split"""

import re
import unittest

from src.translation.utils.mmlu import REGEXES

PATTERN = REGEXES["Italian"]["text_completion"]


class TextCompletionSplit(unittest.TestCase):
    def split(self, text):
        return re.search(PATTERN, text).groups()

    def test_plain_question(self):
        self.assertEqual(
            self.split("Questo indica che... l'uomo e l'uccello appartengono a un clado."),
            ("Questo indica che", "l'uomo e l'uccello appartengono a un clado."),
        )

    def test_ellipsis_inside_the_question(self):
        # The separator is the last ellipsis, the others belong to the quoted passage.
        self.assertEqual(
            self.split("I bucket h(i) + 1, h(i) + 2, ... sono provati. Il contenuto del bucket 2 è... 3."),
            ("I bucket h(i) + 1, h(i) + 2, ... sono provati. Il contenuto del bucket 2 è", "3."),
        )


if __name__ == "__main__":
    unittest.main()
