from utils.logger import get_logger

logger = get_logger()

def test_valid_login(driver):
    logger.info("Step 1: Open login page")
    driver.get("https://www.saucedemo.com/")

    logger.info("Step 2: Enter valid credentials")
    driver.find_element("id", "user-name").send_keys("standard_user")
    driver.find_element("id", "password").send_keys("secret_sauce")

    logger.info("Step 3: Click Login")
    driver.find_element("id", "login-button").click()

    expected = "inventory.html"
    actual = driver.current_url

    logger.info(f"Expected: URL contains '{expected}'")
    logger.info(f"Actual: {actual}")

    assert expected in actual, "❌ Expected inventory page, but login failed"
