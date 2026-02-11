class MainPage:

    def __init__(self, page):
        self.page = page

    def click_logo(self):
        self.page.get_by_label("Home, Starbucks").click()

    def popup(self):
        agree_button = self.page.get_by_role("button", name="Agree")
        if agree_button.is_visible():
            agree_button.click()

    def click_page_name(self):
        self.page.get_by_role("link", name="Menu", exact=True).click()

    def start_order(self):
        self.page.click("text='Start an order'")

