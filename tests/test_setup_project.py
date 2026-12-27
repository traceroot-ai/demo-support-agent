"""Tests for setup_project.validate_host_url.

Run with: python -m unittest discover tests
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import setup_project  # noqa: E402


class ValidateHostUrlTest(unittest.TestCase):
    def test_accepts_https_hosts(self):
        self.assertEqual(
            setup_project.validate_host_url("https://app.traceroot.ai"),
            "https://app.traceroot.ai",
        )

    def test_accepts_loopback_http_hosts(self):
        for host in ("http://localhost:8080", "http://127.0.0.1:8080", "http://[::1]:8080"):
            self.assertEqual(setup_project.validate_host_url(host), host)

    def test_rejects_non_loopback_http_hosts(self):
        for host in ("http://app.traceroot.ai", "http://192.168.1.10:8080"):
            with self.assertRaises(SystemExit):
                setup_project.validate_host_url(host)

    def test_rejects_non_http_schemes_and_hostless_urls(self):
        for host in ("ftp://app.traceroot.ai", "https://", "not a url"):
            with self.assertRaises(SystemExit):
                setup_project.validate_host_url(host)


if __name__ == "__main__":
    unittest.main()
