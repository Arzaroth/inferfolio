import contextlib
import importlib.util
import io
import json
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).with_name("catalog-canary.py")
spec = importlib.util.spec_from_file_location("catalog_canary", SCRIPT)
canary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(canary)

# Each page's plan cards as the provider marked them up on 2026-12-22, cut down
# to the names and prices. `figures` stands for the amounts elsewhere on the page.
CLAUDE = (
    {
        "figures": [0.2, 17, 20, 25, 100, 125, 200, 500],
        "planFigures": {
            "Pro": [17, 200, 20],
            "Max": [100],
            "Ultra": [200],
            "Standard seat": [20, 25],
            "Premium seat": [100, 125],
        },
    },
    """
    <h3>Pro</h3><p>For everyday work</p><span>$17</span>
    <p>Per month with annual subscription discount (<span>$200</span> billed up front).
    <span>$20</span> if billed monthly.</p>
    <h3>Max</h3><p>For all-day work</p><span>$100</span><p>Per month</p><a>Try Claude</a>
    <p>Everything in Pro, plus:</p><p>$100 a month in API credits</p>
    <h3>Ultra</h3><p>For your longest tasks</p><span>$200</span><p>Per month</p><a>Try Claude</a>
    <p>Everything in Max, plus:</p><p>No 5-hour limit</p><p>10x Pro usage every week*</p>
    <p>$200 a month in API credits, up from $100 on Max</p>
    <table><tr><th>Pro</th><th>Max</th><th>Ultra</th></tr>
    <tr><td>Chat</td><td>Yes</td><td>Yes</td><td>Yes</td><td>API credits</td><td>No</td>
    <td>$100/month</td><td>$200/month</td></tr></table>
    <h4>Standard seat</h4><p>More usage than Pro*</p><span>$20</span>
    <p>Per seat / month if billed annually.</p><span>$25</span><p>if billed monthly.</p>
    <h4>Premium seat</h4><p>5x more usage</p><span>$100</span>
    <p>Per seat / month if billed annually.</p><span>$125</span><p>if billed monthly.</p>
    """,
)
CODEX = (
    {
        "figures": [0.4, 8, 20, 25, 40, 100, 200, 500],
        "planFigures": {"Go": [8], "Plus": [20], "Pro": [100, 100, 200, 500], "Business": [20, 25]},
    },
    """
    <h3>Go</h3><p>Lightweight coding tasks.</p><span>$8</span><span>/month</span>
    <h3>Plus</h3><p>A few focused sessions.</p><span>$20</span><span>/month</span>
    <h3>Pro</h3><p>Choose the plan that fits.</p><span>From</span><span>$100</span>
    <span>/month</span><a>Get Pro</a><p>Everything in Plus and:</p>
    <li>Plans at $100, $200, or $500 USD per month</li>
    <h3>Business</h3><p>For your startup.</p><span>$20</span><span>/ user / month*</span>
    <a>Get Business</a><li>Desktop and mobile apps</li><li>Larger machines</li>
    <li>Extend usage with <a>ChatGPT credits</a></li><li>A dedicated workspace</li>
    <li>No training on your data.</li><a>Learn more</a>
    <p>*2+ users, billed annually. $25 per user per month when billed monthly.</p>
    """,
)
GROK = (
    {"figures": [8, 30, 100, 200], "planFigures": {"Plus": [8], "Premium": [30], "Super": [100]}},
    """
    <button>Plus <span>$</span><span>8</span></button>
    <button>Premium <span>$</span><span>30</span></button>
    <button>Super <span>$</span><span>100</span></button>
    <h3>Plus</h3><span>$</span><span>8</span><span>/month</span><p>Everything in Free</p>
    <h3>Premium</h3><span>$</span><span>30</span><span>/month</span><p>Everything in Plus</p>
    <h3>Super</h3><span>$</span><span>100</span><span>/month</span><p>Everything in Premium</p>
    """,
)
OPENCODE = (
    {"figures": [10, 15, 40, 60], "planFigures": {"Go": [10], "Go Plus": [40]}},
    """
    <h3>Go</h3><span>$10</span><span>per month</span><p>Curated models</p>
    <h3>Go Plus</h3><span>$40</span><span>per month</span><p>Everything included in Go</p>
    <p>Higher limits</p><p>Built for larger projects</p><a>Subscribe to Go Plus</a>
    <td>Kimi K3</td><td>$15</td><td>$60</td><td>Go: $15; Go Plus: $60</td>
    """,
)
PAGES = {"claude": CLAUDE, "codex": CODEX, "grok": GROK, "opencode": OPENCODE}


def check(name, edit=lambda cards: cards, **pricing):
    recorded, cards = PAGES[name]
    elsewhere = "".join(f"<td>${f:g} / MTok</td>" for f in recorded["figures"])
    features = "<li>Feature</li>" * canary.PRICE_WITHIN
    page = f"<main>{edit(cards)}{features}</main><h2>API</h2><table>{elsewhere}</table>"
    pricing = {"url": "https://example.com/pricing", "rendered": "server", **recorded, **pricing}
    return canary.check(name, pricing, lambda url: page)


class PlanPrices(unittest.TestCase):
    def reprice(self, name, plan, old, new):
        def edit(cards):
            start = cards.index(f"<h3>{plan}</h3>")
            at = cards.index(old, start)
            return cards[:at] + new + cards[at + len(old) :]

        return check(name, edit)

    def test_an_unmoved_page_is_the_same(self):
        for name in PAGES:
            with self.subTest(name):
                self.assertEqual(check(name)[0], "same")

    def test_a_plan_moving_to_an_amount_shown_elsewhere_is_changed(self):
        for name, plan, old, new, says in [
            ("claude", "Pro", "$20<", "$25<", "Pro at $17, $200, $25, was $17, $200, $20"),
            ("claude", "Max", "$100", "$125", "Max at $125, was $100"),
            ("claude", "Ultra", "$200", "$500", "Ultra at $500, was $200"),
            ("codex", "Plus", "$20", "$25", "Plus at $25, was $20"),
            ("opencode", "Go", "$10", "$15", "Go at $15, was $10"),
            ("codex", "Pro", "$200,", "$25,", "Pro at $100, $100, $25, $500, was"),
            ("codex", "Business", "$25", "$40", "Business at $20, $40, was $20, $25"),
            ("grok", "Premium", "<span>30", "<span>100", "Premium at $100, was $30"),
        ]:
            with self.subTest(f"{name} {plan}"):
                kind, line = self.reprice(name, plan, old, new)
                self.assertEqual(kind, "changed")
                self.assertIn(says, line)
                self.assertNotIn("gone", line)

    def test_a_price_split_across_elements_is_read_whole_at_the_limit(self):
        lead = "<i>x</i>" * (canary.PRICE_WITHIN - 1)
        kind, line = self.reprice(
            "grok", "Premium", "<span>$</span><span>30", f"{lead}<span>$</span><!-- --><span>100"
        )
        self.assertEqual(kind, "changed")
        self.assertIn("Premium at $100, was $30", line)

    def test_a_discount_beside_the_old_price_is_changed(self):
        for old in ("<del>$40</del>", "<span class=\"line-through\">$40</span>"):
            with self.subTest(old):
                kind, line = self.reprice(
                    "opencode", "Go Plus", "<span>$40</span>", f"{old}<span>$15</span>"
                )
                self.assertEqual(kind, "changed")
                self.assertIn("Go Plus at $40, $15, was $40", line)

    def test_a_plan_that_loses_its_price_is_changed(self):
        kind, line = self.reprice("claude", "Max", "$100", "Contact us")
        self.assertEqual(kind, "changed")
        self.assertIn("no price after Max, was $100", line)

    def test_a_renamed_plan_is_changed(self):
        kind, line = check("opencode", lambda c: c.replace("<h3>Go Plus</h3>", "<h3>Go Max</h3>"))
        self.assertEqual(kind, "changed")
        self.assertIn("no price after Go Plus, was $40", line)


class PageFigures(unittest.TestCase):
    def test_an_amount_new_to_the_page_is_changed(self):
        kind, line = check("claude", lambda c: c + "<p>$22</p>")
        self.assertEqual(kind, "changed")
        self.assertIn("$22 new, none gone", line)

    def test_an_amount_gone_from_the_page_is_changed(self):
        kind, line = check("opencode", figures=[10, 15, 40, 60, 90])
        self.assertEqual(kind, "changed")
        self.assertIn("none new, $90 gone", line)

    def test_amounts_are_read_from_text_and_not_from_scripts(self):
        page = "<script>$1</script><style>$2</style><b>$1,234.50</b> &#36;3 <i>$</i><i>4</i>"
        self.assertEqual(canary.figures(canary.text_nodes(page)), [1234.5, 3, 4])


class Unread(unittest.TestCase):
    PRICING = {"url": "https://example.com", "rendered": "server", **CLAUDE[0]}

    def test_a_page_that_refuses_the_fetch_is_unread(self):
        for error in (urllib.error.URLError("refused"), TimeoutError(), ConnectionResetError()):
            read = mock.Mock(side_effect=error)
            self.assertEqual(canary.check("claude", self.PRICING, read)[0], "unread")

    def test_a_page_with_no_amount_is_unread(self):
        read = mock.Mock(return_value="<h1>Checking your browser</h1>")
        self.assertEqual(canary.check("claude", self.PRICING, read)[0], "unread")

    def test_a_page_priced_by_a_script_is_not_fetched(self):
        read = mock.Mock()
        kind, _ = canary.check("kimi", {**self.PRICING, "rendered": "client"}, read)
        self.assertEqual(kind, "unchecked")
        read.assert_not_called()


class ExitStatus(unittest.TestCase):
    def run_main(self, *kinds):
        results = [(k, f"page {i}") for i, k in enumerate(kinds)]
        catalog = {"providers": {str(i): {"pricing": {}} for i in range(len(kinds))}}
        path = mock.Mock(read_text=lambda: json.dumps(catalog))
        out = io.StringIO()
        with (
            mock.patch.object(canary, "CATALOG", path),
            mock.patch.object(canary, "check", side_effect=results),
            contextlib.redirect_stdout(out),
        ):
            return canary.main(), out.getvalue().splitlines()

    def test_only_a_changed_page_fails_the_run(self):
        self.assertEqual(self.run_main("same", "unread", "unchecked")[0], 0)
        status, lines = self.run_main("same", "changed")
        self.assertEqual(status, 1)
        self.assertEqual(lines, ["changed: page 1", "same: page 0"])


class Catalog(unittest.TestCase):
    def test_every_server_page_records_its_plan_prices_among_its_figures(self):
        for name, provider in json.loads(canary.CATALOG.read_text())["providers"].items():
            pricing = provider["pricing"]
            with self.subTest(name):
                if pricing["rendered"] != "server":
                    self.assertNotIn("planFigures", pricing)
                    continue
                self.assertTrue(pricing["planFigures"])
                for plan, amounts in pricing["planFigures"].items():
                    self.assertTrue(amounts, plan)
                    self.assertLessEqual(set(amounts), set(pricing["figures"]), plan)


if __name__ == "__main__":
    unittest.main()
