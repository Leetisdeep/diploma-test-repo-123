"""UI tests for GitHub built with Selenium and the Page Object pattern."""

from typing import Iterator

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.remote.webdriver import WebDriver

from config import GITHUB_UI_URL, HEADLESS
from pages.github_pages import GitHubPages

REPO_FULL_NAME: str = "octocat/Hello-World"
SEARCH_QUERY: str = "Hello-World"


@pytest.fixture()
def driver() -> Iterator[WebDriver]:
    """Create and tear down a Chrome WebDriver instance."""
    options: Options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    browser: WebDriver = webdriver.Chrome(options=options)
    browser.set_page_load_timeout(60)
    yield browser
    browser.quit()


@pytest.fixture()
def github(driver: WebDriver) -> GitHubPages:
    """Return a GitHub page object bound to the current driver."""
    return GitHubPages(driver)


@allure.title("GitHub home page is reachable")
@allure.story("GitHub UI - home page")
@pytest.mark.ui
def test_home_page_is_reachable(github: GitHubPages) -> None:
    """The GitHub home page opens and shows the GitHub title."""
    with allure.step("Open the GitHub home page"):
        github.open_home()
    with allure.step("Verify the URL points to GitHub"):
        assert github.current_url().startswith(GITHUB_UI_URL)
    with allure.step("Verify the page title mentions GitHub"):
        assert "GitHub" in github.page_title()


@allure.title("Repository search returns the expected result")
@allure.story("GitHub UI - search")
@pytest.mark.ui
def test_search_returns_repository(github: GitHubPages) -> None:
    """Searching for a repository shows the expected repository link."""
    with allure.step(f"Search repositories for '{SEARCH_QUERY}'"):
        github.search_repository(SEARCH_QUERY)
    with allure.step(f"Verify '{REPO_FULL_NAME}' is in the results"):
        assert github.find_repository_link(REPO_FULL_NAME).is_displayed()


@allure.title("Repository can be opened from the search results")
@allure.story("GitHub UI - repository page")
@pytest.mark.ui
def test_open_repository_from_search(github: GitHubPages) -> None:
    """Clicking a search result opens the repository page."""
    with allure.step(f"Search repositories for '{SEARCH_QUERY}'"):
        github.search_repository(SEARCH_QUERY)
    with allure.step(f"Open the repository '{REPO_FULL_NAME}'"):
        github.open_repository(REPO_FULL_NAME)
    with allure.step("Verify the repository URL is opened"):
        assert REPO_FULL_NAME in github.current_url()


@allure.title("Issues tab of the repository is available")
@allure.story("GitHub UI - issues")
@pytest.mark.ui
def test_issues_tab_opens(github: GitHubPages) -> None:
    """The Issues tab opens the issues page of the repository."""
    with allure.step(f"Open the repository '{REPO_FULL_NAME}'"):
        github.open_repository_page(REPO_FULL_NAME)
    with allure.step("Click the Issues tab"):
        github.open_issues_tab()
    with allure.step("Verify the Issues page is displayed"):
        assert "/issues" in github.current_url()


@allure.title("GitHub Trending page lists repositories")
@allure.story("GitHub UI - trending")
@pytest.mark.ui
def test_trending_page_opens(github: GitHubPages) -> None:
    """The Trending page opens and lists at least one repository."""
    with allure.step("Open the GitHub Trending page"):
        github.open_trending()
    with allure.step("Verify the Trending URL is loaded"):
        assert "/trending" in github.current_url()
    with allure.step("Verify trending repositories are listed"):
        assert len(github.trending_repositories()) > 0
