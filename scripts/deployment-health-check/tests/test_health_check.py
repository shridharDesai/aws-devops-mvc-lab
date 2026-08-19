import sys
import os
import unittest
from unittest.mock import patch, MagicMock

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

import health_check


class TestHealthCheck(unittest.TestCase):

    @patch("health_check.urllib.request.urlopen")
    def test_healthy_response_returns_zero(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.status = 200

        mock_urlopen.return_value.__enter__.return_value = mock_response

        result = health_check.check_health("http://example.com")

        self.assertEqual(result, 0)

    @patch("health_check.urllib.request.urlopen")
    def test_unhealthy_response_returns_one(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.status = 500

        mock_urlopen.return_value.__enter__.return_value = mock_response

        result = health_check.check_health("http://example.com")

        self.assertEqual(result, 1)

    @patch("health_check.urllib.request.urlopen")
    def test_connection_failure_returns_one(self, mock_urlopen):
        mock_urlopen.side_effect = health_check.urllib.error.URLError(
            "Connection refused"
        )

        result = health_check.check_health("http://example.com")

        self.assertEqual(result, 1)


if __name__ == "__main__":
    unittest.main()
