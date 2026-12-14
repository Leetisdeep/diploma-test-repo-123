"""Page Object Model for the GitHub web UI."""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import EXPLICIT_WAIT, GITHUB_UI_URL


class GitHubPages:
    """Page Object encapsulating GitHub UI interactions."""

    SEARCH_RESULTS = (
        By.CSS_SELECTOR,
        "[data-testid='results-list'], div.search-title",
    )
    ISSUES_TAB = (By.XPATH, "//a[contains(@href, '/issues')]")
    TRENDING_ROWS = (By.CSS_SELECTOR, "article.Box-row")
    BODY = (By.TAG_NAME, "body")
    ISSUES_URL_PART = "/issues"
    TRENDING_URL_PART = "/trending"

    def __init__(self, driver: WebDriver, timeout: int = EXPLICIT_WAIT) -> None:
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, timeout)

    def open_home(self) -> GitHubPages:
        """Open the GitHub home page."""
        self.driver.get(GITHUB_UI_URL)
        self.wait.until(EC.presence_of_element_located(self.BODY))
        return self

    def search_repository(self, query: str) -> GitHubPages:
        """Open the repository search results for the given query."""
        url = f"{GITHUB_UI_URL}/search?q={query}&type=repositories"
        self.driver.get(url)
        self.wait.until(EC.presence_of_element_located(self.SEARCH_RESULTS))
        return self

    def find_repository_link(self, full_name: str) -> WebElement:
        """Return the search result link pointing to the repository."""
        locator = (By.CSS_SELECTOR, f"a[href='/{full_name}']")
        return self.wait.until(EC.presence_of_element_located(locator))

    def open_repository(self, full_name: str) -> GitHubPages:
        """Open a repository page by clicking its search result link."""
        locator = (By.CSS_SELECTOR, f"a[href='/{full_name}']")
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        self.wait.until(EC.url_contains(full_name))
        return self

    def open_repository_page(self, full_name: str) -> GitHubPages:
        """Open a repository page directly by its full name."""
        self.driver.get(f"{GITHUB_UI_URL}/{full_name}")
        self.wait.until(EC.url_contains(full_name))
        return self

    def open_issues_tab(self) -> GitHubPages:
        """Open the Issues tab of the current repository."""
        self.wait.until(EC.element_to_be_clickable(self.ISSUES_TAB)).click()
        self.wait.until(EC.url_contains(self.ISSUES_URL_PART))
        return self

    def open_trending(self) -> GitHubPages:
        """Open the GitHub Trending page."""
        self.driver.get(f"{GITHUB_UI_URL}{self.TRENDING_URL_PART}")
        self.wait.until(EC.presence_of_element_located(self.TRENDING_ROWS))
        return self

    def trending_repositories(self) -> list[WebElement]:
        """Return the repository cards listed on the Trending page."""
        return self.driver.find_elements(*self.TRENDING_ROWS)

    def current_url(self) -> str:
        """Return the current browser URL."""
        return self.driver.current_url

    def page_title(self) -> str:
        """Return the current page title."""
        return self.driver.title
