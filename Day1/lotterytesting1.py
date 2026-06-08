from selenium import webdriver 
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait 
from selenium.webdriver.support import expected_conditions as EC 
import time 

#driver setup
driver=webdriver.Chrome() 
driver.get("http://localhost:3000/home") 
driver.maximize_window() 
driver.find_element(By.XPATH,"//a[text()='Sign Up']").click() 
time.sleep(2) 

#signup with all correct details  
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Username']").send_keys("vyshu") 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Email']").send_keys("vyshupriya1@gmail.com") 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Phone']").send_keys("9392049099") 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Password']").send_keys("1234") 
driver.find_element(By.CSS_SELECTOR,"button[type='submit']").click() 
time.sleep(2) 
print("Account created successfully") 

#logging with wrong email and password  
driver.find_element(By.XPATH,"//span[contains(text(),'Login')]").click() 
time.sleep(3) 
print("<<<<<<<<<<<<<<On login page>>>>>>>>>>>>>>>>>>>>") 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Email']").send_keys("abc@gmail.com") 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Password']").send_keys("890") 
driver.find_element(By.CSS_SELECTOR,"button[type='submit']").click() 
time.sleep(2) 
alert=driver.switch_to.alert 
assert alert.text == "Invalid email or password" 
print("<<<<<<<<<<<<<alert validated successfull>>>>>>>>>>") 
alert.accept() 

#again logging in with correct details 
driver.find_element(By.XPATH,"//a[@href='/login']").click() 
time.sleep(3) 
assert driver.current_url == "http://localhost:3000/login" 
print("<<<<<<<<URL validation passed>>>>>>>>>") 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Email']").send_keys("vyshupriya1@gmail.com") 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Password']").send_keys("1234") 
driver.find_element(By.CSS_SELECTOR,"button[type='submit']").click() 
WebDriverWait(driver,10).until( 
    EC.url_contains("/home") 
) 
time.sleep(3) 
print("<<<<<<<<<<Login successsfull>>>>>>>>") 

#top to bottom scrolling 
for i in range(0,5000,200): 
    driver.execute_script(f"window.scrollTo(0,{i});") 
    time.sleep(0.5) 
print("<<<<<<<<<top to bottom scrolling is done>>>>>>>>>") 

#checking ui alignment of left side bar 
home = driver.find_element(By.XPATH,"//a[@href='/']") 
games = driver.find_element(By.XPATH,"//a[@href='/games']") 
levels = driver.find_element(By.XPATH,"//a[@href='/levels']") 
home_y = home.location['y'] 
games_y = games.location['y'] 
levels_y = levels.location['y'] 
assert abs(home_y - games_y) <= 2    #abs=absolute value  
assert abs(home_y - levels_y) <= 2 
print("<<<<<<<<<Menu items are aligned properly>>>>>>>>>>>>") 

driver.quit()