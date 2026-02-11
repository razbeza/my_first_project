class DrinkDetailsPage:

    def __init__(self, page):
        self.page = page

    def select_size(self, size_name):
        self.page.get_by_role("radio", name=size_name, exact=False).click(force=True)

    def select_from_dropdown(self, label_name, option, index=0):
        dropdown = self.page.get_by_role("combobox", name=label_name, exact=False).nth(index)
        dropdown.select_option(label=option)

    def select_numbers(self, label_name, action):
        numbers = self.page.get_by_role("group", name=label_name, exact=False)
        if action == "+":
            numbers.get_by_role("button", name="Quantity add").click()
        else:
            numbers.get_by_role("button", name="Quantity minus").click()

    def click_nutrition(self):
        self.page.get_by_role("link", name="Full nutrition & ingredients").click()


    def add_to_order(self):
        self.page.get_by_role("button", name="Add to Order").click()

    def cart_count(self):
        return self.page.locator("[data-e2e='cart-order-count']").text_content()