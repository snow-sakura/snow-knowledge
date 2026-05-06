import csv
import os
import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage

def load_csv_data(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def test_login_from_csv(page):
    data_path = os.path.join(os.path.dirname(__file__), "..", "data", "login_data.csv")
    test_data = load_csv_data(data_path)
    
    for data in test_data:
        page.goto("https://www.saucedemo.com")
        
        login_page = LoginPage(page)
        login_page.login(data['username'], data['password'])
        
        expected_success = data['expected_success'].lower() == 'true'
        if expected_success:
            expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
        else:
            expect(page.locator("[data-test='error']")).to_be_visible()