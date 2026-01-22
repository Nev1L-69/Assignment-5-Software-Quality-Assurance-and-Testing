from utils.logger import get_logger

logger = get_logger()

def test_checkout_overview_page(driver):
    driver.get("https://www.saucedemo.com/")

    logger.info("Login")
    driver.find_element("id", "user-name").send_keys("standard_user")
    driver.find_element("id", "password").send_keys("secret_sauce")
    driver.find_element("id", "login-button").click()

    logger.info("Add item to cart")
    driver.find_element("id", "add-to-cart-sauce-labs-backpack").click()

    logger.info("Open cart")
    driver.find_element("class name", "shopping_cart_link").click()

    logger.info("Click Checkout")
    driver.find_element("id", "checkout").click()

    logger.info("Fill user info")
    driver.find_element("id", "first-name").send_keys("Artem")
    driver.find_element("id", "last-name").send_keys("B")
    driver.find_element("id", "postal-code").send_keys("050000")

    logger.info("Click Continue")
    driver.find_element("id", "continue").click()

    expected = "Checkout: Overview"
    actual = driver.find_element("class name", "title").text

    logger.info(f"Expected: {expected}")
    logger.info(f"Actual: {actual}")

    assert expected == actual, "❌ Checkout overview page not opened"
