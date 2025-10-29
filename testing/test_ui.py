from selenium import webdriver
driver = webdriver.Chrome()
driver.get("http://localhost:3000")
assert "IEAP" in driver.title
driver.quit()
