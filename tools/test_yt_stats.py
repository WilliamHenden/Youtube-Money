"""python3 -m unittest tools/test_yt_stats.py"""
import contextlib
import io
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import yt_stats as s  # noqa: E402

VIDEOS = [{"id": "aaa", "title": "Singapore Made Everyone a Homeowner", "seconds": 565},
          {"id": "bbb", "title": "Singapore's 99 Years", "seconds": 40}, {"id": "ccc", "title": "Norway", "seconds": 540}]


class Helpers(unittest.TestCase):
    def test_times(self):
        self.assertEqual([s.seconds("PT9M25S"), s.seconds("PT1H2S"), s.seconds("PT45S")], [565, 3602, 45])
        self.assertEqual(s.clock(65.9), "1:05")

    def test_find_prefers_the_full_video(self):
        self.assertEqual(s.find(VIDEOS, "singapore")["id"], "aaa")
        self.assertEqual(s.find(VIDEOS, "bbb")["id"], "bbb")
        for words in ("dubai", "r"):
            with self.assertRaises(s.Stop):
                s.find(VIDEOS, words)

    def test_moment_on_the_curve(self):
        self.assertEqual(s.at([[0.1, 0.9, 0.5], [0.5, 0.4, 0.3], [1.0, 0.2, 0.2]], 100, 45), (0.4, 0.3))

    def test_hidden_viewers_count_in_the_shares(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            s.shares("Countries", [["GB", 14], ["AE", 0]], 298)
        self.assertIn("4.7%", out.getvalue())
        self.assertIn("(not shown by YouTube)", out.getvalue())
        self.assertNotIn("AE", out.getvalue())


if __name__ == "__main__":
    unittest.main()
