# projekt_06.py: šestý projekt do Engeto Online Python Akademie

# author: Pavel Nováček
# email: gippel@seznam.cz


def test_provider_email(page):
    """
    Checks is there is an e-mail address for web page provider.
    """
    page.mouse.wheel(0, 5000)
    page.wait_for_timeout(1000)

    link = page.get_by_role("link", name="Redakce Hrej.cz", exact=True)
    assert link.is_visible(), "Link is not visible."
    link.click()

    page.wait_for_load_state("domcontentloaded")
    assert "https://hrej.cz/t/redakce" in page.url, "Wrong URL."

    provider_headline = page.get_by_role("heading", name="Provozovatel Hrej.cz", 
                                         level=2, exact=True)
    assert provider_headline.is_visible(), "Headline is not visible."

    provider_email = provider_headline.locator(
        "xpath=following::a[contains(@href, 'mailto')]")

    assert provider_email.first.is_visible(), "No e-mail under the headline."


def test_GTA_6_article(page):
    """
    Checks if its possible to find certain article.
    """
    search_button = page.get_by_role("banner").get_by_role("button").first
    search_button.click()

    page.wait_for_timeout(1000)

    search_box = page.get_by_role("textbox", name="Hledat...")
    search_box.fill("GTA 6 na PS5")
    search_box.press("Enter")

    page.wait_for_load_state("domcontentloaded")
    assert "https://hrej.cz/search?q=GTA+6+na+PS5" in page.url, "Wrong URL."

    link = page.locator(".un-card-headline").first
    link.click()

    page.wait_for_load_state("domcontentloaded")
    comment = page.get_by_text("60 FPS zřejmě jen na PS5 Pro")
    assert comment.is_visible(), "Text is not on the page."


def test_find_game_page(page):
    """
    Checks if its possible to find certain game page of the year 2025.
    """
    link = page.get_by_role("link", name="Hry", exact=True)
    assert link.is_visible(), "Link is not visible."
    link.click()

    page.wait_for_load_state("domcontentloaded")
    assert "https://hrej.cz/games" in page.url, "Wrong URL."

    release_box = page.get_by_role("combobox", name="Vychází Rok", exact=True)
    release_box.select_option(label="Říjen")

    page.wait_for_timeout(1000)

    assert "october" in page.url, "Wrong URL."

    game = page.get_by_text("Ghost of Yōtei")
    assert game.is_visible(), "Game is not visible."
    game.click()

    assert "ghost-of-yotei" in page.url, "Wrong URL."
