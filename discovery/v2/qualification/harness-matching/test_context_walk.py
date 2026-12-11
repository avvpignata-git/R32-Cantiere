"""First cold navigation check, independent of any upstream skill or model."""
import unittest


def follow(index, task):
    """The root points to a shelf; the shelf points to the one relevant document."""
    entry = index["root"][task]
    return entry, index[entry][task]


class ContextWalkTests(unittest.TestCase):
    def test_route_to_one_source_without_reading_unrelated_shelf(self):
        class ReadTrace(dict):
            def __getitem__(self, key):
                reads.append(key)
                return super().__getitem__(key)

        reads = []
        index = ReadTrace(root={"decorrenza": "pratica-a", "integrita": "pratica-b"},
                          **{"pratica-a": {"decorrenza": "a-negativa"},
                             "pratica-b": {"integrita": "b-sinonimo"}})
        self.assertEqual(follow(index, "decorrenza"), ("pratica-a", "a-negativa"))
        self.assertEqual(reads, ["root", "pratica-a"])
