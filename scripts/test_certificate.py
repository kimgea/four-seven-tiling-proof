"""Positive and deliberately broken certificates. Run with python3."""
import unittest

import audit
import read_note
import verify


class Certificate(unittest.TestCase):
    def setUp(self):
        self.lines = (audit.DOCS/'pairs.txt').read_text().splitlines()
        self.note = (audit.DOCS/'construction.md').read_text()

    def test_counts(self):
        self.assertEqual(verify.verify(self.lines), (806,34))

    def test_invalid_lines(self):
        for line, reason in [('1 -4 0 0 0','bounds'), ('1 7 0 11 0','Overlap'),
                             ('1 7 0 1 0','separated'), ('2 7 0 0 0','ID')]:
            with self.subTest(line=line), self.assertRaisesRegex(ValueError,reason):
                verify.verify([line]+self.lines[1:])
        with self.assertRaisesRegex(ValueError,'Incomplete'):
            verify.verify(self.lines[:-1])

    def test_bad_rank(self):
        tag = '<!-- ranks -->\n```\n'
        head,tail = self.note.split(tag)
        with self.assertRaises((ValueError,IndexError)):
            list(read_note.decode(head+tag+'9'+tail[1:]))

    def test_false_weights(self):
        graph = audit.contacts([tuple(map(int,line.split()[1:])) for line in self.lines])
        values = [(0,0)]*840
        values[0] = (34,0)
        with self.assertRaisesRegex(ValueError,'weight at'):
            audit.check_weights(graph, values)


if __name__ == '__main__':
    unittest.main()
