import os
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import make_thumbnails as mt  # noqa: E402

FONTS = os.path.exists(mt.SANS) and os.path.exists(mt.SERIF_I)


@unittest.skipUnless(FONTS, "thumbnail fonts not installed")
class Thumbnails(unittest.TestCase):
    def tiles(self):
        return [Image.new("RGB", (480, 270), (i * 20, 100, 200 - i * 10)) for i in range(12)]

    def test_heading_fills_the_width_for_short_and_long_series(self):
        for series in ("TV", "Disney", "General Knowledge"):
            parts, w, h = mt.fit_heading(series, 12, mt.W - 2 * mt.MARGIN, mt.TOP * 0.86)
            self.assertLessEqual(w, mt.W - 2 * mt.MARGIN)
            self.assertLessEqual(h, mt.TOP * 0.86)
            # either the width or the height is the limit, so the text is as big as it can be
            self.assertTrue(w > (mt.W - 2 * mt.MARGIN) * 0.93 or h > mt.TOP * 0.86 * 0.93, series)

    def test_output_is_2560x1440_and_under_2mb(self):
        img = mt.render({"series": "Disney", "number": 10}, self.tiles(), "red", "Only REAL fans know")
        self.assertEqual(img.size, (2560, 1440))
        with tempfile.TemporaryDirectory() as d:
            q, n = mt.save(img, Path(d) / "a.jpg")
            self.assertLessEqual(n, mt.MAX_BYTES)


    def test_picked_tiles_come_first(self):
        gifs = [{"n": i, "answer_gif": {"type": "image", "url": f"https://x/{i}.jpg"}} for i in range(1, 51)]
        out = mt.tile_sources(gifs, picks=[7, 3, 99])
        self.assertEqual(out[:2], ["https://x/7.jpg", "https://x/3.jpg"])
        self.assertEqual(len(out), 12)
        self.assertEqual(len(set(out)), 12)

    def test_grid4_with_badge_is_2560x1440_and_under_2mb(self):
        img = mt.render({"series": "Marvel", "number": 20}, self.tiles(), "red", "Can you score 40+?",
                        "grid4", "50 QUESTIONS")
        self.assertEqual(img.size, (2560, 1440))
        # the badge sits in the middle of the picture row, in its yellow
        mid = img.crop((0, mt.TOP, mt.W, mt.BOTTOM))
        yellow = dict((c, n) for n, c in mid.getcolors(1 << 22)).get((255, 204, 0), 0)
        self.assertGreater(yellow, 10000)
        with tempfile.TemporaryDirectory() as d:
            q, n = mt.save(img, Path(d) / "b.jpg")
            self.assertLessEqual(n, mt.MAX_BYTES)

    def test_hero_with_question_card(self):
        img = mt.render({"series": "SpongeBob", "number": 26}, self.tiles(), "red", "Only REAL fans would know",
                        "hero", None, "What is the name of Plankton's computer wife?")
        self.assertEqual(img.size, (2560, 1440))
        # the white question card covers a big part of the picture row
        mid = img.crop((0, mt.TOP, mt.W, mt.BOTTOM))
        white = dict((c, n) for n, c in mid.getcolors(1 << 22)).get((255, 255, 255), 0)
        self.assertGreater(white, 200000)


if __name__ == "__main__":
    unittest.main()

    def test_old_picks_without_still_use_giphy_still(self):
        gifs = [{"n": 1, "question_gif": {"source": "giphy", "id": "abc"}, "answer_gif": {"source": "giphy", "id": "def", "still": "https://x/s.gif"}}]
        self.assertEqual(mt.tile_sources(gifs), ["https://x/s.gif", "https://media.giphy.com/media/abc/giphy_s.gif"])
