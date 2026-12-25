import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import slop_scan  # noqa: E402


def rules(text, path="App.tsx"):
    return {f[2] for f in slop_scan.scan_text(path, text)}


BAD = {
    "lorem-ipsum": "<p>Lorem ipsum dolor</p>",
    "placeholder-identity": "<td>John Doe</td>",
    "dead-link": '<a href="#">More</a>',
    "zoom-disabled": '<meta content="width=device-width, user-scalable=no">',
    "unproven-metric": "<p>10,000+ users</p>",
    "hype-copy": "<h1>Supercharge your day</h1>",
    "transition-all": ".a { transition: all .2s; }",
    "default-gradient": ".a { background: linear-gradient(90deg, #8b5cf6, #ec4899); }",
    "gradient-text": '<h1 className="bg-clip-text">Hi</h1>',
    "heavy-shadow": '<div className="shadow-2xl">',
    "focus-outline-removed": "button:focus { outline: none; }",
    "empty-handler": "<button onClick={() => {\n}}>Export</button>",
    "img-without-alt": '<img\n  src="a.png"\n  onError={() => hide()}\n/>',
    "clickable-non-button": "<div\n  className='x'\n  onClick={() => go()}\n>",
}

GOOD = [
    '<a href="#pricing">Pricing</a>',
    "<button onClick={() => save()}>Save</button>",
    '<img src="a.png" alt="" />',
    '<img src={u} onLoad={() => done()} alt="Chart" />',
    "<img {...props} />",
    '<meta content="width=device-width, initial-scale=1, maximum-scale=1.5">',
    '<button className="outline-none focus-visible:ring-2">OK</button>',
    ".a { background: linear-gradient(#0f766e, #134e4a); }",
    '<div role="button" tabIndex={0} onClick={go}>Open</div>',
    "<p>Total: 1,250 ₴</p>",
    "<p>Ромашка аптечная, 50 г</p>",
]


class RuleTests(unittest.TestCase):
    def test_each_rule_fires(self):
        for rule, text in BAD.items():
            with self.subTest(rule=rule):
                self.assertIn(rule, rules(text))

    def test_clean_code_is_silent(self):
        for text in GOOD:
            with self.subTest(text=text):
                self.assertEqual(rules(text), set())

    def test_ignore_comment(self):
        self.assertEqual(rules('<a href="#">x</a> {/* slop-ignore */}'), set())

    def test_fixtures_may_use_fake_content(self):
        self.assertEqual(rules("John Doe", "src/user.test.tsx"), set())
        self.assertEqual(rules("John Doe", "fixtures/users.ts"), set())


class ExitCodeTests(unittest.TestCase):
    def run_main(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = slop_scan.main(list(args))
        return code, out.getvalue()

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            warn = Path(tmp, "warn.css")
            warn.write_text(".a{transition:all 1s}", encoding="utf-8")
            self.assertEqual(self.run_main(tmp)[0], 0)
            self.assertEqual(self.run_main("--strict", tmp)[0], 1)
            Path(tmp, "bad.html").write_text('<a href="#">x</a>', encoding="utf-8")
            code, output = self.run_main("--json", tmp)
            self.assertEqual(code, 1)
            self.assertEqual(json.loads(output)["fail"], 1)
            # a typo in one path must not pass silently
            self.assertEqual(self.run_main(tmp, str(Path(tmp, "nope")))[0], 2)

    def test_empty_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.run_main(tmp)[0], 2)


if __name__ == "__main__":
    unittest.main()
