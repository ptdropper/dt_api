"""Custom exceptions for the Dependency-Track API client."""

# Copyright 2020 Alvin Chen sonoma001@gmail.com
# SPDX-License-Identifier: GPL-2.0+


class Error(Exception):
    """Base class for exceptions in this module."""


class AuthenticationError(Error):
    """Authentication error."""

    def __init__(self, url):
        self.url = url
        self.message = (
            f"An error occurred during authentication against {self.url}\n"
            "Check your API Token and try again"
        )
        super().__init__(self.message)


class AuthorizationError(Error):
    """Authorization error."""

    def __init__(self, description, response):
        self.message = (
            f"{description}\n{response.json()['message']} ({response.status_code})"
        )
        super().__init__(self.message)


class DependencyTrackApiError(Error):
    """Error during a Dependency-Track API request."""

    def __init__(self, description, response):
        self.message = (
            f"{description}: '{response.json()['message']}' ({response.status_code})"
        )
        super().__init__(self.message)
