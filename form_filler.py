# qatar_form_auto.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import winsound  # For Windows alert sound
import sys

# ==================== YOUR CLIENT'S INFORMATION ====================
# EDIT THESE VALUES FOR EACH CLIENT

# Top Section
SLOT_TIME = "08:00"  # Example: "08:00", "09:30", etc.
VISA_TYPE = "Tourism Single"  # Must match exactly: "Tourism Single", "Tourism Multiple", etc.
NATIONALITY = "MOROCCO"  # Must match exactly: "MOROCCO", "ALGERIA - (DZ)", etc.

# Passport/Personal Information
PASSPORT_TYPE = "Ordinary Passport"  # "Ordinary Passport", "Diplomatic Passport", "Identity Card", etc.
FIRST_NAME = "John"
LAST_NAME = "Doe"
GENDER = "M"  # "M" for Male, "F" for Female
DATE_OF_BIRTH = "1990-05-15"  # Format: YYYY-MM-DD
PLACE_OF_BIRTH = "Casablanca"
MARITAL_STATUS = "0"  # "0" for Single, "1" for Married
FATHER_NAME = "Robert Doe"
MOTHER_NAME = "Jane Doe"
OCCUPATION = "Engineer"  # Must match exactly from dropdown
PASSPORT_ISSUE_PLACE = "Casablanca"
PASSPORT_ISSUE_DATE = "2020-01-15"  # Format: YYYY-MM-DD
PASSPORT_EXPIRY_DATE = "2030-01-14"  # Format: YYYY-MM-DD

# Contact Information
RESIDENCE_ADDRESS = "123 Main Street, Casablanca, Morocco"
RESIDENCE_CITY = "Casablanca"
RESIDENCE_ZIPCODE = "20000"
DEPARTURE_DATE = "2024-12-15"  # Format: YYYY-MM-DD
RETURN_DATE = "2024-12-22"  # Format: YYYY-MM-DD

# ==================== MAIN SCRIPT ====================
def beep_alert():
    """Make alert sound when done"""
    try:
        # Windows beep
        winsound.Beep(1000, 1000)  # Frequency, Duration
        winsound.Beep(1500, 500)
    except:
        # If winsound not available, print bell character
        print('\a' * 3)  # Terminal bell

def auto_fill_form():
    print("🚀 Starting Qatar Visa Form Auto-Filler")
    print("=" * 50)
    
    # Initialize Chrome
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    
    try:
        print("\n📌 IMPORTANT:")
        print("1. Please navigate to the Qatar visa form page")
        print("2. Make sure you're on the EXACT page with the form")
        print("3. Wait for the page to fully load")
        input("\nPress Enter when you're on the form page...")
        
        print("\n⏳ Starting to fill form...")
        
        # ========== TOP SECTION ==========
        print("\n📅 1. Filling Top Section...")
        
        # Slot (Time)
        slot_select = Select(driver.find_element(By.ID, "slot"))
        slot_select.select_by_visible_text(SLOT_TIME)
        print(f"   ✓ Slot: {SLOT_TIME}")
        time.sleep(0.3)
        
        # Visa Type
        visa_select = Select(driver.find_element(By.ID, "visa"))
        visa_select.select_by_visible_text(VISA_TYPE)
        print(f"   ✓ Visa: {VISA_TYPE}")
        time.sleep(0.3)
        
        # Nationality
        nationality_select = Select(driver.find_element(By.ID, "nationality"))
        for option in nationality_select.options:
            if NATIONALITY in option.text.upper():
                option.click()
                break
        print(f"   ✓ Nationality: {NATIONALITY}")
        time.sleep(0.5)
        
        # ========== PASSPORT/PERSONAL INFORMATION ==========
        print("\n🛂 2. Filling Passport Information...")
        
        # Find the applicant number from the page
        try:
            # The number is in the h1 tag (like 021849849)
            applicant_h1 = driver.find_element(By.XPATH, "//div[@class='passport-section']//h1")
            applicant_number = applicant_h1.text.split()[-1]
            print(f"   Found applicant number: {applicant_number}")
        except:
            applicant_number = "021849849"  # Fallback from HTML
            print(f"   Using default applicant number: {applicant_number}")
        
        # Travel Document Type
        doc_select = Select(driver.find_element(By.NAME, f"document[{applicant_number}]"))
        doc_select.select_by_visible_text(PASSPORT_TYPE)
        print(f"   ✓ Passport Type: {PASSPORT_TYPE}")
        time.sleep(0.3)
        
        # Name (First Name)
        name_field = driver.find_element(By.ID, f"name{applicant_number}")
        name_field.clear()
        name_field.send_keys(FIRST_NAME)
        print(f"   ✓ First Name: {FIRST_NAME}")
        time.sleep(0.3)
        
        # Surname (Last Name)
        surname_field = driver.find_element(By.ID, f"surname{applicant_number}")
        surname_field.clear()
        surname_field.send_keys(LAST_NAME)
        print(f"   ✓ Last Name: {LAST_NAME}")
        time.sleep(0.3)
        
        # Gender
        if GENDER.upper() == "M":
            gender_field = driver.find_element(By.ID, f"gender-m-{applicant_number}")
        else:  # "F"
            gender_field = driver.find_element(By.ID, f"gender-f-{applicant_number}")
        gender_field.click()
        print(f"   ✓ Gender: {'Male' if GENDER.upper() == 'M' else 'Female'}")
        time.sleep(0.3)
        
        # Date of Birth
        dob_field = driver.find_element(By.ID, f"birthday{applicant_number}")
        dob_field.clear()
        dob_field.send_keys(DATE_OF_BIRTH)
        print(f"   ✓ Date of Birth: {DATE_OF_BIRTH}")
        time.sleep(0.3)
        
        # Place of Birth
        birthplace_field = driver.find_element(By.ID, f"birth_place{applicant_number}")
        birthplace_field.clear()
        birthplace_field.send_keys(PLACE_OF_BIRTH)
        print(f"   ✓ Place of Birth: {PLACE_OF_BIRTH}")
        time.sleep(0.3)
        
        # Marital Status
        if MARITAL_STATUS == "0":
            marital_field = driver.find_element(By.ID, f"marital_status-0-{applicant_number}")
        else:  # "1"
            marital_field = driver.find_element(By.ID, f"marital_status-1-{applicant_number}")
        marital_field.click()
        print(f"   ✓ Marital Status: {'Single' if MARITAL_STATUS == '0' else 'Married'}")
        time.sleep(0.3)
        
        # Father Name
        father_field = driver.find_element(By.ID, f"father_name{applicant_number}")
        father_field.clear()
        father_field.send_keys(FATHER_NAME)
        print(f"   ✓ Father's Name: {FATHER_NAME}")
        time.sleep(0.3)
        
        # Mother Name
        mother_field = driver.find_element(By.ID, f"mother_name{applicant_number}")
        mother_field.clear()
        mother_field.send_keys(MOTHER_NAME)
        print(f"   ✓ Mother's Name: {MOTHER_NAME}")
        time.sleep(0.3)
        
        # Occupation
        occupation_select = Select(driver.find_element(By.ID, f"occupation{applicant_number}"))
        occupation_select.select_by_visible_text(OCCUPATION)
        print(f"   ✓ Occupation: {OCCUPATION}")
        time.sleep(0.3)
        
        # Passport Issue Place
        issue_place_field = driver.find_element(By.ID, f"passport_issued_by{applicant_number}")
        issue_place_field.clear()
        issue_place_field.send_keys(PASSPORT_ISSUE_PLACE)
        print(f"   ✓ Passport Issue Place: {PASSPORT_ISSUE_PLACE}")
        time.sleep(0.3)
        
        # Passport Issue Date
        issue_date_field = driver.find_element(By.ID, f"passport_issue_date{applicant_number}")
        issue_date_field.clear()
        issue_date_field.send_keys(PASSPORT_ISSUE_DATE)
        print(f"   ✓ Passport Issue Date: {PASSPORT_ISSUE_DATE}")
        time.sleep(0.3)
        
        # Passport Expiry Date
        expiry_field = driver.find_element(By.ID, f"passport_expiry{applicant_number}")
        expiry_field.clear()
        expiry_field.send_keys(PASSPORT_EXPIRY_DATE)
        print(f"   ✓ Passport Expiry Date: {PASSPORT_EXPIRY_DATE}")
        time.sleep(0.3)
        
        # ========== CONTACT INFORMATION ==========
        print("\n📞 3. Filling Contact Information...")
        
        # Residence Address
        address_field = driver.find_element(By.ID, "contact_address")
        address_field.clear()
        address_field.send_keys(RESIDENCE_ADDRESS)
        print(f"   ✓ Address: {RESIDENCE_ADDRESS}")
        time.sleep(0.3)
        
        # Residence City
        city_field = driver.find_element(By.ID, "contact_city")
        city_field.clear()
        city_field.send_keys(RESIDENCE_CITY)
        print(f"   ✓ City: {RESIDENCE_CITY}")
        time.sleep(0.3)
        
        # Residence Zipcode
        zip_field = driver.find_element(By.ID, "contact_postcode")
        zip_field.clear()
        zip_field.send_keys(RESIDENCE_ZIPCODE)
        print(f"   ✓ Zipcode: {RESIDENCE_ZIPCODE}")
        time.sleep(0.3)
        
        # Departure Date
        departure_field = driver.find_element(By.ID, "departure_date")
        departure_field.clear()
        departure_field.send_keys(DEPARTURE_DATE)
        print(f"   ✓ Departure Date: {DEPARTURE_DATE}")
        time.sleep(0.3)
        
        # Return Date
        return_field = driver.find_element(By.ID, "return_date")
        return_field.clear()
        return_field.send_keys(RETURN_DATE)
        print(f"   ✓ Return Date: {RETURN_DATE}")
        time.sleep(0.3)
        
        # ========== FINAL STEPS ==========
        print("\n✅ 4. Final Steps...")
        
        # Agreement Checkbox
        agreement_checkbox = driver.find_element(By.ID, "agreement-checkbox")
        if not agreement_checkbox.is_selected():
            agreement_checkbox.click()
            print("   ✓ Agreement Checked")
        time.sleep(0.5)
        
        # Scroll to show everything
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(0.5)
        
        print("\n" + "=" * 50)
        print("🎉 FORM FILLING COMPLETED SUCCESSFULLY!")
        print("=" * 50)
        print("\n📋 Please verify all information is correct:")
        print("   1. Check all fields are filled correctly")
        print("   2. Solve the reCAPTCHA manually")
        print("   3. Click 'Next Step' button when ready")
        
        # Make alert sound
        beep_alert()
        
        # Keep browser open
        input("\n🔔 ALERT SOUND PLAYED! Press Enter to close browser...")
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to close browser...")
    finally:
        driver.quit()
        print("\n👋 Browser closed.")

# ==================== RUN THE SCRIPT ====================
if __name__ == "__main__":
    auto_fill_form()