from selenium import webdriver
import time

# Khởi động Chrome
driver = webdriver.Chrome()

# Mở Google thử nghiệm
driver.get("https://www.google.com")

print("✅ Chrome + Selenium hoạt động!")

time.sleep(3)   # chờ 3 giây
driver.quit()
