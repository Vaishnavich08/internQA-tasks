from selenium import webdriver 
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait 
from selenium.webdriver.support import expected_conditions as EC 
import time 
 
#driver setup
driver=webdriver.Chrome() 
driver.get("http://localhost:3000/home") 
driver.maximize_window() 
driver.find_element(By.CSS_SELECTOR, "a[href*='login']").click() 
time.sleep(3) 
 
#Logging account with details 
print("<<<<<<<<<<<On login page>>>>>>>>>>>>>") 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Email']").send_keys("vyshupriya1@gmail.com") 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Password']").send_keys("1234") 
driver.find_element(By.CSS_SELECTOR,"button[type='submit']").click() 
time.sleep(3) 
 
#Performing wallet operations 
driver.find_element(By.CSS_SELECTOR, "a[href*='/wallets']").click() 
time.sleep(2) 
WebDriverWait(driver,5).until(EC.url_contains("/wallets")) 
print("<<<<<<<<<<<Correctly clicked wallets>>>>>>>>>>>>>") 
driver.find_element(By.XPATH,"//button[contains(text(),'Add Funds')]").click() 
element=WebDriverWait(driver,5).until( 
    EC.visibility_of_element_located((By.XPATH,"//h2[contains(text(),'Add Money to Wallet')]")) 
) 
print("<<<<<<<<<Element is visible:",element.text,">>>>>>>>>") 
driver.find_element(By.XPATH,"//input[@placeholder='Enter amount']").send_keys("100") 
time.sleep(2) 
print("<<<<<<<<<Entered Amount 100rs>>>>>>>>>>") 
 
# Payment flow runs until "Proceed to Pay"; after that, payment is manual 
driver.find_element(By.XPATH,"//button[contains(text(),'Proceed to Pay')]").click() 
time.sleep(2) 
print("<<<<<<<<<<<Clicked Proceed to Pay button>>>>>>>>>>>>>") 
time.sleep(15) 
 
# After payment, script continues from home page 
WebDriverWait(driver,5).until(EC.url_contains("/home")) 
print("<<<<<<< On home page >>>>>>>>>>") 
 
#performing operations in levels 
driver.find_element(By.CSS_SELECTOR, "a[href='/levels']").click() 
print("<<<<<<<<<<<< Clicked on levels >>>>>>>>>>>>>>") 
first_join=WebDriverWait(driver,10).until( 
    EC.element_to_be_clickable((By.XPATH,"(//button[text()='JOIN'])[1]")) 
) 
first_join.click() 
print("<<<<<<<<<<Clicked join button>>>>>>>>>>>") 
time.sleep(2) 
driver.find_element(By.XPATH,"//button[contains(text(),'PAY NOW')]").click() 
time.sleep(3) 

# Handle payment alert of games 
alert=driver.switch_to.alert 
assert alert.text == "Payment of ₹100 successful!" 
alert.accept() 
print("<<<<<<<<<<<Alert displayed and accepted>>>>>>>>>>>>>>") 
time.sleep(2) 
 
#performing operations in games 
driver.find_element(By.CSS_SELECTOR, "a[href='/games']").click() 
time.sleep(2) 
print("<<<<<<<<<<Clicked on Games >>>>>>>>>>>>") 
WebDriverWait(driver, 10).until( 
    EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Play Now')]")) 
).click() 
time.sleep(3) 
driver.find_element(By.XPATH, "//button[normalize-space(text())='14']").click() 
driver.find_element(By.XPATH, "//button[normalize-space(text())='28']").click() 
print("<<<<<<<<<<Selected lucky number >>>>>>>>>>") 
time.sleep(4) 
print("<<<<<<<<<< Pay via wallet is clicked manually >>>>>>>>>>>") 

# Handle payment alert of games 
WebDriverWait(driver, 10).until(EC.alert_is_present()) 
alert = driver.switch_to.alert 
print("<<<<<<<<<<<<<<Alert says:",alert.text,">>>>>>>>>>>>>>>>>") 
alert.accept() 
time.sleep(2) 
driver.quit() 