from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
# Launch browser
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.saucedemo.com/v1/")

# LOGIN
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

#  ADD PRODUCT
# Add Sauce Labs Backpack to cart

add_button = WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, "//div[text()='Sauce Labs Backpack']/following::button[1]"))
)
add_button.click()

time.sleep(3)
#VERIFY CART
try:
    cart_count = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    ).text

    assert cart_count == "1", f"Expected 1, but got {cart_count}"
    print("✅ Test Passed: Item added to cart successfully")
    time.sleep(3)
except Exception as e:
    print("❌ Test Failed:", e)

driver.quit()
