import json
import os
import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage

def load_test_data(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

def test_login_from_json(page):
    data_path = os.path.join(os.path.dirname(__file__), "..", "data", "login_data.json")
    test_data = load_test_data(data_path)
    
    for data in test_data:
        page.goto("https://www.saucedemo.com")
        
        login_page = LoginPage(page)
        login_page.login(data['username'], data['password'])
        
        if data['expected_success']:
            expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
        else:
            expect(page.locator("[data-test='error']")).to_be_visible()