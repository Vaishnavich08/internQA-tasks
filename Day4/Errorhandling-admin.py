import logging 
from selenium import webdriver 
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait,Select 
from selenium.webdriver.support import expected_conditions as EC 
import time 
 
#logging setup 
logging.basicConfig( 
    filename="test.log", 
    level=logging.INFO, 
    format="%(asctime)s - %(levelname)s - %(message)s" ) 

#driver setup 
driver=webdriver.Chrome() 
driver.get("http://localhost:3000/admin/login") 
driver.maximize_window() 
time.sleep(2) 

#login details 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Enter your email']").send_keys("admin@lotterynetwork.com") 
driver.find_element(By.CSS_SELECTOR,"input[placeholder='Enter your password']").send_keys("1234") 
driver.find_element(By.XPATH,"//button[text()='Login']").click() 
WebDriverWait(driver,5).until( 
    EC.visibility_of_element_located((By.XPATH,"//span[text()='LottoAdmin']"))
) 
driver.find_element(By.XPATH,"//span[text()='Draws']").click()  
WebDriverWait(driver,5).until(EC.url_contains('http://localhost:3000/admin/draws')) 
print("<<<<<<<< url contains /draws>>>>>>>>>") 

#Entering details into create draw 
driver.find_element(By.CSS_SELECTOR,"a[href='/admin/draws/create']").click()
time.sleep(2)  
print("<<<<<<<<< Clicked on create draw >>>>>>>>>") 

#Entering details into create draw 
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
 
# ----------------------- Draw Date --------------------------- 
draw_date = driver.find_element(By.NAME, "drawDate") 
draw_date.send_keys("2026-06-20T18:00") 
actual_draw_date = draw_date.get_attribute("value") 
print("Draw Date Value:", actual_draw_date) 
if actual_draw_date != "2026-06-20T18:00": 
    logging.error( 
        f"Draw Date Failed. Expected: 2026-06-20T18:00 Actual: {actual_draw_date}") 
    driver.save_screenshot("drawdate_error.png") 
 
# ---------------------- Start Date --------------------------- 
start_date = driver.find_element(By.NAME, "drawstartDate") 
start_date.send_keys("2026-06-20T18:00") 
actual_start_date = start_date.get_attribute("value") 
print("Start Date Value:", actual_start_date) 
if actual_start_date != "2026-06-20T18:00": 
    logging.error( 
        f"Draw Start Date Failed. Expected: 2026-06-20T18:00 Actual: {actual_start_date}") 
    driver.save_screenshot("drawstartdate_error.png") 
 
# ---------------------- End Date --------------------------- 
end_date = driver.find_element(By.NAME, "drawendDate") 
end_date.send_keys("2026-06-20T18:00") 
actual_end_date = end_date.get_attribute("value") 
print("End Date Value:", actual_end_date) 
if actual_end_date != "2026-06-20T18:00": 
    logging.error( 
        f"Draw End Date Failed. Expected: 2026-06-20T18:00 Actual: {actual_end_date}") 
    driver.save_screenshot("drawenddate_error.png") 
 
#entering rng,status and description 
driver.find_element(By.NAME,"rngSeedHash").send_keys("RNG2026MEGA987654321") 
time.sleep(1) 
 
#handling status dropdown 
dropdown=driver.find_element(By.TAG_NAME,"select") 
status=Select(dropdown) 
status.select_by_value("scheduled") 
time.sleep(1) 
 
elements = driver.find_elements(By.NAME, "description") 
for element in elements: 
    if element.is_displayed(): 
        element.send_keys( 
            "Participate in the Mega Lucky June Draw for a chance to win exciting cash prizes.") 
        break 
time.sleep(2) 
print("<<<<<< All details entered in draw>>>>>>>") 
 
#Clicking create draw button 
driver.find_element(By.XPATH,"//button[text()='Create Draw']").click() 
time.sleep(5) 

driver.quit()