"""REST API tests for the GitHub public API."""

from typing import Any, Dict, Iterator

import allure
import pytest
import requests

from config import GITHUB_API_URL, GITHUB_TOKEN

TIMEOUT: int = 30
REPO_FULL_NAME: str = "octocat/Hello-World"
MISSING_REPO: str = "octocat/this-repo-does-not-exist-99999"
SEARCH_QUERY: str = "pytest"
BAD_TOKEN: str = "ghp_invalid_token_for_diploma_project_000000"

requires_token = pytest.mark.skipif(
    not GITHUB_TOKEN,
    reason="GITHUB_TOKEN is not configured in .env",
)


@pytest.fixture(scope="session")
def api() -> Iterator[requests.Session]:
    """Return a requests session preconfigured for the GitHub API."""
    session: requests.Session = requests.Session()
    session.headers.update(
        {
            "Accept": "application/vnd.github+json",
            "User-Agent": "diploma-qa-automation",
        }
    )
    if GITHUB_TOKEN:
        session.headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"
    yield session
    session.close()


@allure.title("GET /user returns the authenticated user")
@allure.story("GitHub REST API - authenticated user")
@pytest.mark.api
@requires_token
def test_get_authenticated_user(api: requests.Session) -> None:
    """GET /user with a valid token returns 200 and the user login."""
    with allure.step("Send GET /user with a valid token"):
        response: requests.Response = api.get(
            f"{GITHUB_API_URL}/user", timeout=TIMEOUT
        )
    with allure.step("Verify the status code is 200"):
        assert response.status_code == 200
    with allure.step("Verify the response contains a login"):
        payload: Dict[str, Any] = response.json()
        assert payload.get("login")


@allure.title("GET /repos/octocat/Hello-World returns the repository")
@allure.story("GitHub REST API - repositories")
@pytest.mark.api
def test_get_repository(api: requests.Session) -> None:
    """GET a public repository returns 200 and the expected full name."""
    url: str = f"{GITHUB_API_URL}/repos/{REPO_FULL_NAME}"
    with allure.step(f"Send GET {url}"):
        response: requests.Response = api.get(url, timeout=TIMEOUT)
    with allure.step("Verify the status code is 200"):
        assert response.status_code == 200
    with allure.step("Verify the repository full name"):
        payload: Dict[str, Any] = response.json()
        assert payload.get("full_name") == REPO_FULL_NAME


@allure.title("GET /search/repositories finds repositories for pytest")
@allure.story("GitHub REST API - search")
@pytest.mark.api
def test_search_repositories(api: requests.Session) -> None:
    """GET repository search returns a non-empty result set."""
    params: Dict[str, str] = {"q": SEARCH_QUERY, "per_page": "5"}
    with allure.step(f"Send GET /search/repositories with q={SEARCH_QUERY}"):
        response: requests.Response = api.get(
            f"{GITHUB_API_URL}/search/repositories",
            params=params,
            timeout=TIMEOUT,
        )
    with allure.step("Verify the status code is 200"):
        assert response.status_code == 200
    with allure.step("Verify the response contains search results"):
        payload: Dict[str, Any] = response.json()
        assert payload.get("total_count", 0) > 0
        assert payload.get("items")


@allure.title("GET a non-existent repository returns 404")
@allure.story("GitHub REST API - negative cases")
@pytest.mark.api
def test_get_missing_repository_returns_404(api: requests.Session) -> None:
    """GET a missing repository returns 404 Not Found."""
    url: str = f"{GITHUB_API_URL}/repos/{MISSING_REPO}"
    with allure.step(f"Send GET {url}"):
        response: requests.Response = api.get(url, timeout=TIMEOUT)
    with allure.step("Verify the status code is 404"):
        assert response.status_code == 404
    with allure.step("Verify the Not Found message is returned"):
        payload: Dict[str, Any] = response.json()
        assert payload.get("message") == "Not Found"


@allure.title("GET /user with an invalid token returns 401")
@allure.story("GitHub REST API - negative cases")
@pytest.mark.api
def test_get_user_with_bad_token_returns_401(api: requests.Session) -> None:
    """GET /user with an invalid token returns 401 Unauthorized."""
    bad_headers: Dict[str, str] = {"Authorization": f"Bearer {BAD_TOKEN}"}
    with allure.step("Send GET /user with an invalid token"):
        response: requests.Response = api.get(
            f"{GITHUB_API_URL}/user",
            headers=bad_headers,
            timeout=TIMEOUT,
        )
    with allure.step("Verify the status code is 401"):
        assert response.status_code == 401
