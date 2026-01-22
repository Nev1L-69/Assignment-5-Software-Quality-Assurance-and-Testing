from utils.logger import get_logger

logger = get_logger()

def test_add_product_to_cart(driver):
    driver.get("https://www.saucedemo.com/")

    logger.info("Login")
    driver.find_element("id", "user-name").send_keys("standard_user")
    driver.find_element("id", "password").send_keys("secret_sauce")
    driver.find_element("id", "login-button").click()

    logger.info("Step 1: Add item to cart")
    driver.find_element("id", "add-to-cart-sauce-labs-backpack").click()

    logger.info("Step 2: Open cart")
    driver.find_element("class name", "shopping_cart_link").click()

    expected = "Sauce Labs Backpack"
    actual = driver.find_element("class name", "inventory_item_name").text

    logger.info(f"Expected: {expected}")
    logger.info(f"Actual: {actual}")

    assert expected == actual, "❌ Product name in cart is not correct"
