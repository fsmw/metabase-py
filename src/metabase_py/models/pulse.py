"""Pulse models for metabase-py.

Pulses are scheduled reports that can be sent via email or Slack.
"""

from typing import Any

from pydantic import Field

from metabase_py.models.common import MetabaseModel, TimestampMixin


class PulseChannel(MetabaseModel):
    """A delivery channel for a pulse.

    Attributes:
        id: Channel ID
        pulse_id: Parent pulse ID
        channel_type: Channel type (email, slack, etc.)
        schedule_type: Schedule type (hourly, daily, weekly, monthly)
        schedule_day: Day for weekly/monthly schedules (monday, tuesday, etc.)
        schedule_hour: Hour for schedule (0-23)
        schedule_frame: Frame for monthly (start, mid, end)
        recipients: List of recipient objects
        recipient_types: Types of recipients
        details: Channel-specific details
        enabled: Whether channel is enabled
    """

    id: int | None = None
    pulse_id: int | None = None
    channel_type: str | None = None
    schedule_type: str | None = None
    schedule_day: str | None = None
    schedule_hour: int | None = None
    schedule_frame: str | None = None
    recipients: list[dict[str, Any]] = Field(default_factory=list)
    recipient_types: list[str] = Field(default_factory=list)
    details: dict[str, Any] | None = None
    enabled: bool = True


class PulseCard(MetabaseModel):
    """A card (question) included in a pulse.

    Attributes:
        id: Card ID
        pulse_id: Parent pulse ID
        card_id: Card to include
        dashboard_card_id: Dashboard card ID
        sequence_order: Order in the pulse
    """

    id: int | None = None
    pulse_id: int | None = None
    card_id: int | None = None
    dashboard_card_id: int | None = None
    sequence_order: int | None = None


class Pulse(TimestampMixin):
    """Pulse (scheduled report) model.

    Attributes:
        id: Pulse ID
        name: Pulse name
        cards: Cards included in pulse
        channels: Delivery channels
        skip_if_empty: Skip sending if no results
        collection_id: Collection to save pulse in
        collection: Collection object
        creator_id: User who created pulse
        creator: Creator object
        archived: Whether pulse is archived
        dashboard_id: Dashboard to include (if dashboard pulse)
        parameters: Pulse parameters
    """

    id: int | None = None
    name: str | None = None
    cards: list[PulseCard] = Field(default_factory=list)
    channels: list[dict[str, Any]] = Field(default_factory=list)
    skip_if_empty: bool = False
    collection_id: int | None = None
    collection: dict | None = None
    creator_id: int | None = None
    creator: dict | None = None
    archived: bool = False
    dashboard_id: int | None = None
    parameters: list[dict[str, Any]] = Field(default_factory=list)


class CreatePulseRequest(MetabaseModel):
    """Request body for creating a pulse.

    Attributes:
        name: Pulse name (required)
        cards: Cards to include (required)
        channels: Delivery channels (required)
        skip_if_empty: Skip if no results
        collection_id: Collection to save in
        dashboard_id: Dashboard to include
        parameters: Pulse parameters
    """

    name: str
    cards: list[dict[str, Any]]
    channels: list[dict[str, Any]]
    skip_if_empty: bool = False
    collection_id: int | None = None
    dashboard_id: int | None = None
    parameters: list[dict[str, Any]] | None = None


class UpdatePulseRequest(MetabaseModel):
    """Request body for updating a pulse."""

    name: str | None = None
    cards: list[dict[str, Any]] | None = None
    channels: list[dict[str, Any]] | None = None
    skip_if_empty: bool | None = None
    archived: bool | None = None
