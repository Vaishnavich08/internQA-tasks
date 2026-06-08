from selenium import webdriver 
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait 
from selenium.webdriver.support import expected_conditions as EC 
from selenium.webdriver.support.ui import Select 
import time 
 
#driver setup 
driver=webdriver.Chrome() 
driver.get("http://localhost:3000/admin/login") 
driver.maximize_window() 
time.sleep(2) 
 
#login with valid admin credentials 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Enter your email']").send_keys("admin@lotterynetwork.com") 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Enter your password']").send_keys("1234") 
driver.find_element(By.XPATH,"//button[text()='Login']").click() 
WebDriverWait(driver,5).until( 
    EC.visibility_of_element_located((By.XPATH,"//span[text()='LottoAdmin']")) 
) 
 
#Clicking Draw 
driver.find_element(By.XPATH,"//span[text()='Draws']").click() 
WebDriverWait(driver,5).until( 
    EC.url_contains('http://localhost:3000/admin/draws') 
) 
print("<<<<<<<< url contains /draws>>>>>>>>>") 
driver.find_element(By.XPATH,"//a[text()='       Create Draw']").click() 
time.sleep(2)  
print("<<<<<<<<< Clicked on create draw >>>>>>>>>") 
 
 
#Entering details to create draw 
driver.find_element(By.CSS_SELECTOR,"[type='number']").send_keys("1")  
time.sleep(1) 
driver.find_element(By.NAME,"name").send_keys("Mega Lucky June Draw") 
time.sleep(1) 
driver.find_element(By.NAME,"prizePool").send_keys("50000") 
time.sleep(1) 
driver.find_element(By.NAME,"ticketPrice").send_keys("1000") 
time.sleep(1) 
driver.find_element(By.NAME,"maxEntries").send_keys("50") 
time.sleep(1) 
driver.find_element(By.NAME,"minEntries").send_keys("10") 
time.sleep(1) 
driver.find_element(By.NAME, "drawDate").send_keys("2004-06-20T18:00") 
time.sleep(1) 
driver.find_element(By.NAME, "drawstartDate").send_keys("2004-06-20T18:00") 
time.sleep(1) 
driver.find_element(By.NAME, "drawendDate").send_keys("2004-06-20T18:00") 
time.sleep(1) 
driver.find_element(By.NAME,"rngSeedHash").send_keys("RNG2026MEGA987654321") 
time.sleep(1) 
 
#handling dropdown for status 
dropdown=driver.find_element(By.TAG_NAME,"select") 
status=Select(dropdown) 
status.select_by_value("scheduled") 
time.sleep(1) 
 
# Enter description into the visible description field 
elements = driver.find_elements(By.NAME, "description") 
for element in elements: 
    if element.is_displayed(): 
        element.send_keys( 
            "Participate in the Mega Lucky June Draw for a chance to win exciting cash prizes." 
        ) 
        break 
time.sleep(2) 
print("<<<<<< All details entered in draw>>>>>>>") 
 
#Clicking Create draw button 
driver.find_element(By.XPATH,"//button[text()='Create Draw']").click() 
time.sleep(2) 
driver.quit() 