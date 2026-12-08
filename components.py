"""Dependency-Track component endpoint helpers."""

# Copyright 2020 Alvin Chen sonoma001@gmail.com
# SPDX-License-Identifier: GPL-2.0+

import logging

from exceptions import DependencyTrackApiError

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


class Components:
    """Class dedicated to component-related Dependency-Track endpoints."""

    session = None
    api = None
    paginated_param_payload = None

    def list_components(self):
        """List all components accessible to the authenticated user.

        API Endpoint: GET /component

        :return: a list of components
        :rtype: list
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + "/component",
            params=self.paginated_param_payload,
        )
        if response.status_code == 200:
            return response.json()

        description = "Unable to get a list of components"
        raise DependencyTrackApiError(description, response)

    def get_component_dependency(self, uuid):
        """Get details of a component dependency.

        API Endpoint: GET /dependency/component/{uuid}

        :param uuid: the UUID of the component to be analyzed
        :type uuid: str
        :return: the requested component dependency
        :rtype: dict
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + f"/dependency/component/{uuid}",
            params=self.paginated_param_payload,
        )
        if response.status_code == 200:
            return response.json()

        description = f"Error while getting dependency for component {uuid}"
        raise DependencyTrackApiError(description, response)
