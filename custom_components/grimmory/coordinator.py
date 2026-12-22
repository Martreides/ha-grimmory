# Copyright (C) 2026 Michiel Cornelissen
# This file is part of ha-grimmory
# SPDX-License-Identifier: GPL-3.0-only
"""Grimmory data update coordinator"""

import logging
from datetime import timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .api import GrimmoryApiClient
from .const import CONF_LIBRARY_ID, DOMAIN

_LOGGER = logging.getLogger(__name__)


class GrimmoryCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Fetch data for selected Grimmory books."""

    def __init__(
        self,
        hass: HomeAssistant,
        entry: ConfigEntry,
        api_client: GrimmoryApiClient,
    ) -> None:
        """Initialize the coordinator."""
        self.api_client = api_client
        self.library_id = entry.data.get(CONF_LIBRARY_ID)
        self.book_ids = [book["book_id"] for book in entry.options.get("books", [])]

        super().__init__(
            hass,
            _LOGGER,
            config_entry=entry,
            name=DOMAIN,
            update_interval=timedelta(minutes=5),
        )

    async def _async_update_data(self) -> dict[str, Any]:
        """Fetch data for all selected books."""
        books = {}

        for book_id in self.book_ids:
            books[book_id] = await self.api_client.get_book(book_id)

        last_read_book = await self.api_client.get_last_read_book(self.library_id)

        distributions = await self.api_client.get_reading_book_distributions()

        return {
            "books": books,
            "distributions": distributions,
            "last_read_book": last_read_book,
        }
