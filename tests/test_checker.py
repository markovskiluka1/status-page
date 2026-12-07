from unittest.mock import MagicMock, patch

import requests

from app.checker import SITES, check


def test_sites_configured():
    assert "https://github.com" in SITES
    assert "https://finki.ukim.mk" in SITES


def test_check_success():
    mock_resp = MagicMock()
    mock_resp.ok = True
    mock_resp.elapsed.total_seconds.return_value = 0.25

    with patch("app.checker.requests.get", return_value=mock_resp) as mock_get:
        up, seconds = check("https://github.com")

    assert up is True
    assert seconds == 0.25
    mock_get.assert_called_once_with("https://github.com", timeout=5)


def test_check_request_exception():
    with patch("app.checker.requests.get", side_effect=requests.RequestException("boom")):
        up, seconds = check("https://finki.ukim.mk")

    assert up is False
    assert seconds is None