"""Source-level design contracts for the real Fraud Analytics web dashboard.

They do not claim browser screenshot or BigQuery data parity.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class NexusenaFraudDesignTests(unittest.TestCase):
    def test_real_report_loads_portfolio_brand_without_losing_bi_controls(self):
        html = (ROOT / "webapp/static/index.html").read_text(encoding="utf-8")
        self.assertIn('href="/static/nexusena-design.css"', html)
        self.assertIn("NEXUSENA / RISK INTELLIGENCE", html)
        self.assertIn("NEXUSENA / FINANCIAL ANALYTICS", html)
        self.assertIn("Executive Fraud Overview", html)
        self.assertIn('rel="icon" type="image/svg+xml" href="/static/seo/favicon.svg"', html)
        icon = (ROOT / "webapp/static/seo/favicon.svg").read_text(encoding="utf-8")
        self.assertIn("#4ea8ff", icon.lower())
        self.assertIn("#8f9bff", icon.lower())

        self.assertIn("aria-current=", html)
        self.assertIn("navigationButton.setAttribute('aria-current'", html)
        self.assertIn('id="backend-pill" data-state="connecting"', html)
        self.assertIn('id="state" data-state="loading" role="status"', html)
        self.assertIn('id="retry-data-btn" type="button" hidden', html)
        self.assertIn("addEventListener('click', loadAll)", html)
        self.assertIn("retryButton.hidden = false", html)
        self.assertIn("sourceStatus.dataset.state = 'connecting'", html)
        self.assertIn("'state state-error' : 'state state-loading'", html)
        self.assertIn("target.dataset.state = error ? 'error' : 'loading'", html)
        self.assertIn("sourceStatus.dataset.state = 'unavailable'", html)
        self.assertIn("Source timestamp unavailable", html)
        self.assertNotIn("meta.refreshed_at || Date.now()", html)
        self.assertNotIn("'BigQuery live'", html)
        self.assertIn("'#4ea8ff', '#8f9bff', '#487fd8'", html)
        self.assertIn("Model Performance Analysis", html)
        self.assertIn('id="page-nav"', html)

    def test_design_preserves_light_readable_analytics_canvas_and_dark_nexusena_nav(self):
        css = (ROOT / "webapp/static/nexusena-design.css").read_text(encoding="utf-8")
        self.assertIn("#071829", css)
        self.assertIn("#4ea8ff", css)
        self.assertIn(".report-canvas", css)
        self.assertIn(".sidebar", css)
        self.assertIn("prefers-reduced-motion", css)
        self.assertIn("scroll-snap-type:x proximity", css)
        self.assertIn("--teal:#4ea8ff", css)
        self.assertIn(".top-actions .btn.primary", css)

        self.assertIn("flex-flow:row nowrap", css)
        self.assertIn("overflow-x:auto", css)
        self.assertIn("@media(max-width:820px)", css)
        self.assertIn("body.light .sidebar", css)
        self.assertIn("body.light .topbar h1", css)
        self.assertIn("body.light .nav-btn.active", css)
        self.assertIn("body.light .pill.live", css)
        self.assertIn(".state.state-loading", css)
        self.assertIn(".state.state-error", css)
        self.assertIn(".nexusena-retry-data[hidden]", css)


if __name__ == "__main__":
    unittest.main()
