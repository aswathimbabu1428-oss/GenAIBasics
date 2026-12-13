from playwright.sync_api import Page, sync_playwright
#chromium->cricbuzz->livesc
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    #Navigate to cricbuzz website
    #page.goto("https://www.cricbuzz.com/") simple page got 
    page.goto(
    "https://www.cricbuzz.com/",
    wait_until="domcontentloaded") # this to laod since network idle wont be good for cricbuzz since it has a lot of dynamic content
    #page.wait_for_load_state("networkidle")this is not good for cricbuzz since it has a lot of dynamic content
    #page.wait_for_selector(".flex.flex-col.gap-3.my-2") my code
    #score = page.inner_text(".flex.flex-col.gap-3.my-2")my code
    #print(score)my code
    #print("taking a screenshot of live score page.....")my code
    #page.screenshot(path="cricbuzz_livescore.png")my code
    scoreboard = page.locator("a[href*='/live-cricket-scores/']").first
    # Step 3: Wait until the score card is visible
    print("Waiting for cricket score...")
    scoreboard.wait_for(state="visible",timeout=15000)
    score = scoreboard.inner_text()
    print("\nLatest Cricket Score:")
    print(score)
    # Step 5: Take screenshot
    page.screenshot(path="score.png")
    print("\nSaved score.png")
    browser.close() #python cricbuzz_score.py 