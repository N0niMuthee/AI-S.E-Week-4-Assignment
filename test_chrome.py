

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
from datetime import datetime


class LoginTestAutomation:
    """Automated Login Testing with Selenium"""
    
    def __init__(self, base_url):
        self.base_url = base_url
        self.driver = None
        self.test_results = []
        
    def setup(self):
        """Initialize browser"""
        print(" Setting up browser...")
        options = webdriver.ChromeOptions()
        options.add_argument('--start-maximized')
        
        try:
            self.driver = webdriver.Chrome(options=options)
            self.driver.get(self.base_url)
            print(f"✅ Browser opened: {self.base_url}\n")
            time.sleep(2)
        except Exception as e:
            print(f"❌ Error setting up browser: {e}")
            print("Make sure ChromeDriver is installed!")
            raise
    
    def teardown(self):
        """Close browser"""
        if self.driver:
            self.driver.quit()
            print("\n✅ Browser closed")
    
    def perform_login(self, username, password):
        """Perform login action"""
        try:
            # Find username field
            username_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            username_field.clear()
            username_field.send_keys(username)
            print(f"  ✓ Entered username: {username}")
            
            # Find password field
            password_field = self.driver.find_element(By.ID, "password")
            password_field.clear()
            password_field.send_keys(password)
            print(f"  ✓ Entered password: {'*' * len(password)}")
            
            # Click submit button
            submit_button = self.driver.find_element(By.ID, "submit")
            submit_button.click()
            print("  ✓ Clicked submit button")
            
            # Wait for response
            time.sleep(2)
            return True
            
        except Exception as e:
            print(f"  ❌ Login action failed: {e}")
            return False
    
    def verify_success(self):
        """Check if login was successful"""
        try:
            # Wait for success message
            success_element = WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located((By.CLASS_NAME, "post-title"))
            )
            
            if "Logged In Successfully" in success_element.text:
                print("  ✅ Success message found!")
                return True
            
            return False
            
        except TimeoutException:
            return False
    
    def verify_error(self):
        """Check if error message appears"""
        try:
            # Wait for error message
            error_element = WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located((By.ID, "error"))
            )
            
            error_text = error_element.text
            print(f"  ✅ Error message found: '{error_text}'")
            return True
            
        except TimeoutException:
            print("  ❌ No error message found")
            return False
    
    def run_test(self, test_id, description, username, password, should_succeed):
        """Run a single test case"""
        print(f"\n{'='*70}")
        print(f"🧪 TEST CASE: {test_id}")
        print(f"{'='*70}")
        print(f"Description: {description}")
        print(f"Username: {username if username else '(empty)'}")
        print(f"Password: {'*' * len(password) if password else '(empty)'}")
        print(f"Expected: {'SUCCESS' if should_succeed else 'FAILURE'}")
        print(f"{'-'*70}")
        
        start_time = datetime.now()
        
        # Navigate to login page
        self.driver.get(self.base_url)
        time.sleep(1)
        
        # Perform login
        login_success = self.perform_login(username, password)
        
        if not login_success:
            result = "FAILED"
            reason = "Could not perform login action"
        else:
            # Verify result
            if should_succeed:
                success = self.verify_success()
                result = "PASSED" if success else "FAILED"
                reason = "Login successful as expected" if success else "Expected success but got error"
            else:
                error_found = self.verify_error()
                result = "PASSED" if error_found else "FAILED"
                reason = "Login failed as expected" if error_found else "Expected error but got success"
        
        # Calculate duration
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        # Store result
        self.test_results.append({
            'test_id': test_id,
            'description': description,
            'result': result,
            'duration': duration,
            'reason': reason
        })
        
        # Print result
        status_icon = "✅" if result == "PASSED" else "❌"
        print(f"\n{status_icon} TEST {result}")
        print(f"Reason: {reason}")
        print(f"Duration: {duration:.2f}s")
        print(f"{'='*70}")
        
        time.sleep(1)
    
    def generate_report(self):
        """Generate test execution report"""
        print(f"\n\n{'#'*70}")
        print(f"#{'TEST EXECUTION REPORT'.center(68)}#")
        print(f"{'#'*70}\n")
        
        total = len(self.test_results)
        passed = sum(1 for r in self.test_results if r['result'] == 'PASSED')
        failed = total - passed
        success_rate = (passed / total * 100) if total > 0 else 0
        total_duration = sum(r['duration'] for r in self.test_results)
        
        print(" SUMMARY")
        print("━" * 70)
        print(f"  Total Tests:      {total}")
        print(f"  Passed:           {passed} ✅")
        print(f"  Failed:           {failed} ❌")
        print(f"  Success Rate:     {success_rate:.1f}%")
        print(f"  Total Duration:   {total_duration:.2f}s")
        print()
        
        print(" DETAILED RESULTS")
        print("━" * 70)
        print(f"{'Test ID':<12} {'Description':<30} {'Result':<10} {'Duration':<10}")
        print("-" * 70)
        
        for result in self.test_results:
            icon = "✅" if result['result'] == 'PASSED' else "❌"
            print(f"{result['test_id']:<12} {result['description']:<30} "
                  f"{icon} {result['result']:<10} {result['duration']:.2f}s")
        
        print(f"\n{'#'*70}\n")
        
        if success_rate == 100:
            print(" ALL TESTS PASSED! 🎉\n")
        else:
            print(f" {failed} test(s) failed. Review and fix.\n")
        
        return success_rate


def main():
    """Main execution"""
    print("\n" + "="*70)
    print("AUTOMATED LOGIN TESTING WITH SELENIUM".center(70))
    print("="*70)
    print("\nAuthor: Maureen Gathoni")
    print("Date: November 2025")
    print("Framework: Selenium WebDriver\n")
    
    # Test URL - using practice test automation site
    BASE_URL = "https://practicetestautomation.com/practice-test-login/"
    
    # Valid credentials for this demo site
    VALID_USERNAME = "student"
    VALID_PASSWORD = "Password123"
    
    print(f"Target URL: {BASE_URL}")
    print(f"Valid Credentials: {VALID_USERNAME} / {VALID_PASSWORD}\n")
    
    # Initialize test automation
    test_automation = LoginTestAutomation(BASE_URL)
    
    try:
        # Setup browser
        test_automation.setup()
        
        # Define test cases
        print(" Executing Test Suite...\n")
        
        # Test 1: Valid credentials
        test_automation.run_test(
            test_id="TC001",
            description="Valid Login Credentials",
            username=VALID_USERNAME,
            password=VALID_PASSWORD,
            should_succeed=True
        )
        
        # Test 2: Invalid username
        test_automation.run_test(
            test_id="TC002",
            description="Invalid Username",
            username="invaliduser",
            password=VALID_PASSWORD,
            should_succeed=False
        )
        
        # Test 3: Invalid password
        test_automation.run_test(
            test_id="TC003",
            description="Invalid Password",
            username=VALID_USERNAME,
            password="wrongpassword",
            should_succeed=False
        )
        
        # Test 4: Empty username
        test_automation.run_test(
            test_id="TC004",
            description="Empty Username",
            username="",
            password=VALID_PASSWORD,
            should_succeed=False
        )
        
        # Test 5: Empty password
        test_automation.run_test(
            test_id="TC005",
            description="Empty Password",
            username=VALID_USERNAME,
            password="",
            should_succeed=False
        )
        
        # Generate report
        success_rate = test_automation.generate_report()
        
        # Save report to file
        with open('selenium_test_report.txt', 'w') as f:
            f.write("SELENIUM LOGIN TEST REPORT\n")
            f.write("="*70 + "\n\n")
            f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"URL: {BASE_URL}\n\n")
            f.write(f"Total Tests: {len(test_automation.test_results)}\n")
            f.write(f"Passed: {sum(1 for r in test_automation.test_results if r['result'] == 'PASSED')}\n")
            f.write(f"Success Rate: {success_rate:.1f}%\n")
        
        print(" Test report saved to 'selenium_test_report.txt'\n")
        
    except Exception as e:
        print(f"\n Test execution error: {e}")
        
    finally:
        # Cleanup
        test_automation.teardown()
        print("\n" + "="*70)
        print("TEST EXECUTION COMPLETE".center(70))
        print("="*70 + "\n")


if __name__ == "__main__":
    # Check if selenium is installed
    try:
        import selenium
        print(" Selenium is installed")
        main()
    except ImportError:
        print("\nPlease install selenium:")
        print("  pip install selenium")
        print("\nAlso download ChromeDriver:")
        print("  https://chromedriver.chromium.org/")