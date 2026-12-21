"""Local checkout regression: pip install playwright; playwright install chromium; python tests/checkout.py."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

FILE = Path(__file__).resolve().parents[1] / "index.html"
with sync_playwright() as p:
    browser = p.chromium.launch()
    for width, height in ((390,844),(320,568),(1280,800)):
        context = browser.new_context(viewport={"width":width,"height":height}, reduced_motion="reduce")
        context.route("http*", lambda route: route.abort())
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.add_init_script("""
          if (!sessionStorage.plcTestStarted) {
            localStorage.setItem("plc-cart", JSON.stringify([{mid:"suet",name:"invalid",size:"",photo:"invalid",qty:3}]));
            sessionStorage.plcTestStarted = '1';
          }
          Object.defineProperty(navigator, "clipboard", {configurable:true,value:{
            writeText: () => window.blockCopy ? Promise.reject(Error("blocked")) : Promise.resolve()
          }});
        """)
        page.goto(FILE.as_uri(),wait_until="domcontentloaded")
        page.locator("#openCart").click()
        expect(page.locator("#orderActions")).to_be_hidden()
        page.keyboard.press("Escape")
        expect(page.locator("#openCart")).to_be_focused()
        page.locator('[data-quick="suet"]' if width > 768 else '.card a[data-open="suet"]').click()
        expect(page.locator("#pd")).to_be_visible()
        opt = page.locator('[name="ps"]').nth(1)
        size = opt.locator("xpath=following-sibling::span").inner_text()
        opt.click()
        page.locator('#pdThumbs [data-k="1"]').click()
        page.locator("#pdAdd").click()
        page.locator("#pdClose").click()
        page.locator("#openCart").click()
        expect(page.locator("#drawer")).to_be_visible()
        expect(page.locator("#shopierPay")).to_be_hidden()
        assert size in page.locator("#orderSummary").input_value()
        assert "fotoğraf 2" in page.locator("#orderSummary").input_value()
        page.locator('#items [data-d="1"]').click()
        expect(page.locator("#cartCount")).to_have_text("2")
        page.locator("#checkout").click()
        expect(page.locator("#copied")).to_contain_text("Özet kopyalandı")
        page.evaluate("window.blockCopy=true")
        page.locator("#checkout").click()
        expect(page.locator("#orderSummary")).to_be_focused()
        assert page.locator("#orderSummary").evaluate("el=>el.selectionEnd") > 0
        page.reload(wait_until="domcontentloaded")
        page.locator("#openCart").click()
        expect(page.locator("#cartCount")).to_have_text("2")
        page.locator("#items [data-remove]").click()
        expect(page.locator("#orderActions")).to_be_hidden()
        assert not errors, errors
        print(f"PASS {width}×{height}")
        context.close()
