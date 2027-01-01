"""Render the actual published recipe's Liquid URL without calling JokeAPI."""
from pathlib import Path
import unittest
from urllib.parse import parse_qs, urlsplit

from liquid import Environment
import yaml


SETTINGS = yaml.safe_load((Path(__file__).resolve().parents[1] / "src/settings.yml").read_text())


class SafeModeTests(unittest.TestCase):
    def test_setting_default_matches_explicit_option_value(self):
        field = next(f for f in SETTINGS["custom_fields"] if f["keyname"] == "safe_mode")
        self.assertEqual(field["default"], "on")
        self.assertEqual(field["options"], [{"On": "on"}, {"Off": "off"}])

    def test_only_explicit_off_disables_safety(self):
        template = Environment().parse(SETTINGS["polling_url"])
        for value, expected in [(None, True), ("", True), ("on", True),
                                ("On", True), (" ON ", True), ("unknown", True),
                                ("off", False), ("Off", False), (" OFF ", False)]:
            for lang in ("en", "de", "fr"):
                with self.subTest(value=value, lang=lang):
                    context = {"lang": lang}
                    if value is not None:
                        context["safe_mode"] = value
                    url = urlsplit(template.render(context))
                    self.assertEqual(url.netloc, "v2.jokeapi.dev")
                    self.assertEqual(url.path, "/joke/Any")
                    params = parse_qs(url.query, keep_blank_values=True)
                    self.assertEqual(params["lang"], [lang])
                    self.assertEqual(params["blacklistFlags"], ["racist,sexist"])
                    self.assertEqual("safe-mode" in params, expected)

    def test_blank_language_defaults_to_english(self):
        url = Environment().parse(SETTINGS["polling_url"]).render()
        self.assertIn("lang=en", url)
        self.assertIn("&safe-mode", url)


if __name__ == "__main__":
    unittest.main()
