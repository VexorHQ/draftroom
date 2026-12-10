"""Draftroom regression tests. Run: PYTHONNOUSERSITE=0 python3 tests/test_draftroom.py"""
import pathlib, sys
from playwright.sync_api import sync_playwright

URL = pathlib.Path(__file__).resolve().parent.parent.joinpath("index.html").as_uri()
fails = []
def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    pg = b.new_page(viewport={"width":1280,"height":900})
    dialogs = []
    pg.on("dialog", lambda d: (dialogs.append(d.message), d.accept()))
    pg.goto(URL); pg.evaluate("localStorage.clear()"); pg.reload()
    # sample + fearless symmetric lock: Ahri picked game1, disabled in game2
    pg.click("#sample")
    check("sample loads game2", "Game 2" in pg.inner_text("#games"))
    check("fearless locks earlier pick", pg.is_disabled("button.cbtn:has-text('Ahri')"))
    # editing earlier game cannot pick champion picked later (Renekton is a game2 ban here, use Sylas ban) -> pick check via steps injection
    pg.evaluate("""() => { const d=JSON.parse(localStorage.getItem('draftroom'));
      d.games[1].steps=['Azir','Vi','Ashe','Sejuani','Rakan','Nautilus','Sylas'];
      localStorage.setItem('draftroom', JSON.stringify(d)); }""")
    pg.reload()  # still game2; Sylas picked here
    pg.click("#games button:nth-child(1)")
    check("symmetric lock blocks later pick in earlier game", pg.is_disabled("button.cbtn:has-text('Sylas')"))
    # format truncation preserves hidden games
    pg.select_option("#fmt", "5")
    pg.evaluate("""() => { const d=JSON.parse(localStorage.getItem('draftroom'));
      d.games[4].steps=['Zed']; localStorage.setItem('draftroom', JSON.stringify(d)); }""")
    pg.reload(); pg.select_option("#fmt", "3"); pg.select_option("#fmt", "5")
    check("Bo5->Bo3->Bo5 restores game5", "(1/20)" in pg.inner_text("#games button:nth-child(5)"))
    # violation warning when fearless re-enabled over violating data
    pg.evaluate("""() => { const d=JSON.parse(localStorage.getItem('draftroom'));
      d.fearless=false; d.games[0].steps=['Azir','Vi','Ashe','Sejuani','Rakan','Nautilus','Ahri'];
      d.games[1].steps=['Sylas','Vi','Renekton','Ornn','Bard','Lulu','Ahri'];
      localStorage.setItem('draftroom', JSON.stringify(d)); }""")
    pg.reload(); pg.check("#fearless")
    check("violation warning shown", pg.is_visible("#warn") and "Ahri" in pg.inner_text("#warn"))
    check("confirm dialog used", any("violations" in m for m in dialogs))
    # reset asks confirmation
    n=len(dialogs); pg.click("#reset")
    check("reset confirms", len(dialogs)>n)
    # undo/redo + focus returns to search after pick
    pg.evaluate("localStorage.clear()"); pg.reload()
    pg.click("button.cbtn:has-text('Aatrox')")
    check("focus back to search after pick", pg.evaluate("document.activeElement.id")=="search")
    check("live region announces step", "locked in" in pg.inner_text("#live"))
    pg.click("#undo"); check("undo removes step", "step 1 of 20" in pg.inner_text("#turn"))
    pg.click("#redo"); check("redo restores step", "step 2 of 20" in pg.inner_text("#turn"))
    # editable pool persists
    pg.fill("[data-pool-player='0']", "TestPlayer"); pg.dispatch_event("[data-pool-player='0']", "change")
    pg.fill("[data-pool-comfort='0']", "Gnar, Jax, NotAChamp"); pg.dispatch_event("[data-pool-comfort='0']", "change")
    pg.reload()
    check("pool player persists", pg.input_value("[data-pool-player='0']")=="TestPlayer")
    check("pool comfort validated+persisted", pg.input_value("[data-pool-comfort='0']")=="Gnar, Jax")
    # side swap + winner + score + per-game notes
    pg.click("#swap")
    check("swap puts Opponent blue", pg.input_value("#nameB")=="Opponent")
    pg.select_option("#winner", "B")
    check("score updates", "1 – 0" in pg.inner_text("#score"))
    pg.fill("#notes", "game one note")
    pg.click("#games button:nth-child(2)")
    check("notes are per game", pg.input_value("#notes")=="")
    pg.click("#games button:nth-child(1)")
    check("game1 note restored", pg.input_value("#notes")=="game one note")
    # mobile no horizontal overflow
    pg.evaluate("localStorage.clear()"); pg.reload(); pg.click("#sample")
    pg.set_viewport_size({"width":390,"height":844})
    check("mobile no overflow", pg.evaluate("document.documentElement.scrollWidth<=390"))
    pg.screenshot(path=str(pathlib.Path(__file__).parent.parent/"qa-mobile.png"), full_page=True)
    pg.set_viewport_size({"width":1280,"height":900}); pg.reload()
    pg.screenshot(path=str(pathlib.Path(__file__).parent.parent/"qa-desktop.png"), full_page=True)
    b.close()
print(f"\n{len(fails)} failures")
sys.exit(1 if fails else 0)
