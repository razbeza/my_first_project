class MenuNavigationPage:

    def __init__(self, page):
        self.page = page

    def open_menu(self):
        self.page.get_by_role("link", name="Menu", exact=True).click()

    def select_category(self, category_name, index=0):
        category = self.page.get_by_role("link", name=category_name).nth(index)
        category.click()


