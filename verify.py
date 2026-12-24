"""Check the built guide in Chromium. Requires Playwright and Microsoft Edge."""
from io import BytesIO
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright
from pypdf import PdfReader

DIST = Path(__file__).resolve().parent / "dist"

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(channel="msedge")
    page = browser.new_page(reduced_motion="reduce")
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    pages = sorted(DIST.glob("*.html"))
    assert len(pages) == 7

    for file in pages:
        for width in (320, 390, 768, 1440):
            page.set_viewport_size({"width": width, "height": 900})
            page.goto(file.as_uri())
            assert page.locator("h1").count() == 1, file.name
            assert page.evaluate("document.documentElement.scrollWidth === innerWidth"), (file.name, width)
            assert page.locator("img:not([alt])").count() == 0, file.name
            assert page.evaluate("Array.from(document.images).every(i => i.complete && i.naturalWidth > 0)"), file.name
        for link in page.locator("a").all():
            href = link.get_attribute("href")
            if href.startswith("https://"):
                assert link.get_attribute("target") == "_blank"
                assert set(link.get_attribute("rel").split()) >= {"noopener", "noreferrer"}
            elif href.startswith("#"):
                assert page.locator(href).count() == 1
            else:
                target = urlsplit(href)
                target_file = DIST / unquote(target.path.lstrip("/"))
                assert target_file.is_file(), href
                if target.fragment:
                    assert f'id="{unquote(target.fragment)}"' in target_file.read_text(encoding="utf-8"), href

    page.goto((DIST / "index.html").as_uri())
    page.keyboard.press("Tab")
    skip = page.get_by_role("link", name="Skip to content")
    assert skip.evaluate("node => node === document.activeElement")
    assert skip.evaluate("node => getComputedStyle(node).outlineStyle") != "none"
    page.get_by_role("link", name="Explore the engineering").click()
    assert page.get_by_role("heading", name="Inside Interceptor 007").count() == 1
    monitor = page.locator("summary").filter(has_text="Monitor")
    monitor.focus()
    page.keyboard.press("Enter")
    assert monitor.locator("..").get_attribute("open") is not None
    assert page.locator(".steps details[open]").count() == 1

    page.goto((DIST / "problem.html").as_uri())
    glossary = page.locator("summary").filter(has_text="Microplastics")
    glossary.focus()
    page.keyboard.press("Enter")
    assert glossary.locator("..").get_attribute("open") is not None

    page.goto((DIST / "educator-toolkit.html").as_uri())
    assert page.locator(".toolkit ol li").count() == 3
    assert page.get_by_role("button", name="Print activity").count() == 1
    page.evaluate("window.print = () => { window.printRequested = true; }")
    page.get_by_role("button", name="Print activity").click()
    assert page.evaluate("window.printRequested")
    assert len(PdfReader(BytesIO(page.pdf(prefer_css_page_size=True))).pages) == 1

    assert not errors, errors
    print("Passed seven pages at four widths, local links and assets, keyboard controls, and one-page toolkit print layout.")

