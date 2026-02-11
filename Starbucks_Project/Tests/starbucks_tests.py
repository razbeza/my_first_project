from Starbucks_Project.Pages.main_page import MainPage

class TestMainPage:
    def test_start_an_order(self, setup_playwright):
        main_page = MainPage(setup_playwright)
        main_page.click_logo()
        main_page.popup()
        main_page.start_order()
        assert "/menu" in setup_playwright.url





from Starbucks_Project.Pages.find_a_store_page import FindAStorePage

class TestFindAStorePage:
    def test_search_tel_aviv(self, setup_playwright):
        store_page = FindAStorePage(setup_playwright)
        store_page.open_stores_page()
        store_page.search_store("Tel Aviv")
        assert not store_page.have_results()

    def test_search_new_york(self, setup_playwright):
        store_page = FindAStorePage(setup_playwright)
        store_page.open_stores_page()
        store_page.search_store("New York")
        assert store_page.have_results()





from Starbucks_Project.Pages.menu_navigation_page import MenuNavigationPage

class TestCategoriesPage:
    def test_click_cold_tea(self, setup_playwright):
        nav_page = MenuNavigationPage(setup_playwright)
        nav_page.open_menu()
        nav_page.select_category("Cold Tea", index=1)
        assert "/cold-tea" in setup_playwright.url

    def test_click_cold_tea_from_sidebar(self, setup_playwright):
        nav_page = MenuNavigationPage(setup_playwright)
        nav_page.open_menu()
        nav_page.select_category("Cold Tea", index=0)
        assert "/cold-tea" in setup_playwright.url




from Starbucks_Project.Pages.menu_drinks_page import MenuDrinksPage

class TestMenuDrinksPage:
    def test_loop_click_drinks(self, setup_playwright):
        setup_playwright.goto("https://www.starbucks.com/menu/drinks/matcha")
        drinks = ["Iced Matcha Latte", "Iced Double Berry Matcha", "Protein Matcha", "Sugar-Free Caramel Protein Matcha"]
        for drink in drinks:
            drink_page = MenuDrinksPage(setup_playwright)
            drink_page.select_drink(drink)
            assert "product" in setup_playwright.url
            setup_playwright.go_back()



from Starbucks_Project.Pages.drink_details_page import DrinkDetailsPage

class TestDrinkDetailsPage:
    def test_click_nutrition(self, setup_playwright):
        setup_playwright.goto("https://www.starbucks.com/menu/product/873068641/iced")
        drink_page = DrinkDetailsPage(setup_playwright)
        drink_page.click_nutrition()
        assert "/nutrition" in setup_playwright.url
