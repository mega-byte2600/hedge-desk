"""README accuracy regression guard.

Found 2026-12-26 (Saturday polish): ``web/README.md`` told readers to serve
``web/`` with a plain static server (the root README and the server both say
the data routes live in ``hedge_desk.server``), claimed "All shipped data is
synthetic" (the opposite of the no-synthetic-data rule), and counted six
research-desk views. The root README listed "Eight tabs" including a
Scenario lab and Multi-agent desk that are not in the nav, and omitted
Desk 7 (Bonds & Rates) from the MVP series. These tests pin the READMEs to
the nav and registry that actually ship, so the drift cannot silently return.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _nav_labels() -> list[str]:
    html = (ROOT / "web" / "index.html").read_text(encoding="utf-8")
    return re.findall(r'data-nav="[a-z-]+"[^>]*><span>[^<]*</span>\s*([^<]+)</a>', html)


def test_root_readme_nav_matches_shipped_nav():
    labels = _nav_labels()
    assert len(labels) == 10, labels
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "Ten nav entries" in readme
    for label in labels:
        assert label.strip() in readme, label
    assert "Eight tabs" not in readme
    assert "Scenario lab" not in readme
    assert "Multi-agent desk" not in readme


def test_root_readme_mvp_series_includes_desk7():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "7. **Bonds & Rates Desk:**" in readme


def test_web_readme_does_not_contradict_data_or_serving_rules():
    readme = (ROOT / "web" / "README.md").read_text(encoding="utf-8")
    lowered = readme.lower()
    assert "all shipped data is synthetic" not in lowered
    assert "http.server" not in readme
    assert "six research-desk" not in lowered
    assert "data unavailable" in lowered
    assert "hedge_desk.server" in readme
