from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


BASE_URL = "https://adnabu-store-assignment1.myshopify.com/"


class HomePage:

    SEARCH_BOX = (By.NAME, "q")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    PRODUCT_ITEM = (By.CSS_SELECTOR, ".product-item")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def search_product(self, product_name):
        search_box = self.wait.until(
            EC.visibility_of_element_located(self.SEARCH_BOX)
        )

        search_box.clear()
        search_box.send_keys(product_name)

        self.driver.find_element(*self.SEARCH_BUTTON).click()

    def open_product(self):
        product = self.wait.until(
            EC.element_to_be_clickable(self.PRODUCT_ITEM)
        )

        product.click()


class CartPage:

    ADD_TO_CART_BUTTON = (By.NAME, "add")
    CART_COUNT = (By.CSS_SELECTOR, ".cart-count")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_to_cart(self):
        add_button = self.wait.until(
            EC.element_to_be_clickable(self.ADD_TO_CART_BUTTON)
        )

        add_button.click()

    def verify_product_added(self):
        cart = self.wait.until(
            EC.visibility_of_element_located(self.CART_COUNT)
        )

        return cart.text == "1"


def get_driver():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    return driver


def test_search_and_add_to_cart():

    driver = get_driver()

    try:
        driver.get(BASE_URL)

        home_page = HomePage(driver)
        cart_page = CartPage(driver)

        home_page.search_product("T-shirt")
        home_page.open_product()

        cart_page.add_to_cart()

        assert cart_page.verify_product_added()

        print("Test Passed Successfully")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_search_and_add_to_cart()