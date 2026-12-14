import unittest

from trail import changes


class TrailTests(unittest.TestCase):
    def test_pointer(self):
        self.assertEqual(list(changes({}, {"a/b~": 1})), [("+", "/a~1b~0")])

    def test_types(self):
        self.assertEqual(list(changes([True], [1])), [("~", "/0")])

    def test_removed_branch(self):
        self.assertEqual(list(changes({"a": [1]}, {})), [("-", "/a")])

