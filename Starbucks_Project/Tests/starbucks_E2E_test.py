from Starbucks_Project.Pages.main_page import MainPage
from Starbucks_Project.Pages.menu_navigation_page import MenuNavigationPage
from Starbucks_Project.Pages.menu_drinks_page import MenuDrinksPage
from Starbucks_Project.Pages.drink_details_page import DrinkDetailsPage

class TestSetOrderE2E:
    def test_order_e2e(self, setup_playwright):
        main_page = MainPage(setup_playwright)
        main_page.click_logo()
        main_page.click_menu()

        nav_page = MenuNavigationPage(setup_playwright)
        nav_page.select_category("Hot Coffee", index=1)

        drink_page = MenuDrinksPage(setup_playwright)
        drink_page.select_drink("Caramel Brulée Latte")

        details_page = DrinkDetailsPage(setup_playwright)
        details_page.select_size("Tall")
        details_page.select_from_dropdown("Milk", "Soy", index=0)
        details_page.select_from_dropdown("Milk", "Steamed Hot", index=1)
        details_page.select_from_dropdown("Toppings", "No Whipped Cream", index=0)
        details_page.select_from_dropdown("Toppings", "Light Caramel Brulée Topping", index=1)
        details_page.select_numbers("Caramel Brulée Sauce", "+")
        details_page.select_numbers("Shots", "-")
        details_page.select_from_dropdown("Espresso & Shot Options", "Decaf Espresso Roast")
        details_page.add_to_order()
        count = details_page.cart_count()
        assert count == "1"



