class FindAStorePage:

    def __init__(self, page):
        self.page = page

    def open_stores_page(self):
        self.page.get_by_role("link", name="Find a store").click()

    def search_store(self, city):
        self.page.get_by_placeholder("Find a store").fill(city)
        self.page.keyboard.press("Enter")
        self.page.wait_for_timeout(2000)

    def have_results(self):
        return self.page.get_by_role("button", name="favorite").first.is_visible()

