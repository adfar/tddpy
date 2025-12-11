import pytest
from selenium import webdriver


@pytest.fixture
def browser():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()


def test_can_start_a_todo_list(browser):
    # Edith has heard about a cool new online to-do app.
    # She goes to check out its homepage
    browser.get("http://localhost:8000")

    # She notices the page title and header mention to-do lists
    assert "To-Do" in browser.title

    # She is invited to enter a to-do item straight away
    pytest.fail("Finish the test!")

    # [...]

    # Satisfied, she goes back to sleep