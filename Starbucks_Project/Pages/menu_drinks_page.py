class MenuDrinksPage:

    def __init__(self, page):
        self.page = page

    def select_drink(self, drink_name):
       drink = self.page.get_by_role("link", name=drink_name, exact=True)
       drink.click()
