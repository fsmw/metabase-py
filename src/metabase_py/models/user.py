"""User models for metabase-py."""

from datetime import datetime

from pydantic import Field

from metabase_py.models.common import MetabaseModel


class UserGroupMembership(MetabaseModel):
    """User group membership.

    Attributes:
        id: Membership ID
        group_id: Group ID
        group: Group object
        is_group_manager: Whether user is group manager
    """

    id: int | None = None
    group_id: int | None = None
    group: dict | None = None
    is_group_manager: bool = False


class User(MetabaseModel):
    """User model.

    Attributes:
        id: User ID
        email: User's email address
        first_name: User's first name
        last_name: User's last name
        common_name: Full name (first_name + last_name)
        is_superuser: Whether user is an admin
        is_active: Whether user is active
        google_auth: Whether user uses Google auth
        ldap_auth: Whether user uses LDAP auth
        sso_source: SSO source
        date_joined: When user joined
        last_login: Last login time
        group_ids: IDs of groups user belongs to
        personal_collection_id: ID of user's personal collection
        group_memberships: User's group memberships
        can_access硫 Database: Whether user can access databases
        can_access_subscription: Whether user can access subscriptions
        can_access_dashboard: Whether user can access dashboards
        can_access_question: Whether user can access questions
        can_access_collection: Whether user can access collections
    """

    id: int | None = None
    email: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    common_name: str | None = None
    is_superuser: bool = False
    is_active: bool = True
    google_auth: bool = False
    ldap_auth: bool = False
    sso_source: str | None = None
    date_joined: datetime | None = None
    last_login: datetime | None = None
    group_ids: list[int] = Field(default_factory=list)
    personal_collection_id: int | None = None
    group_memberships: list[UserGroupMembership] = Field(default_factory=list)
    can_access_database: bool | None = None
    can_access_subscription: bool | None = None
    can_access_dashboard: bool | None = None
    can_access_question: bool | None = None
    can_access_collection: bool | None = None


class CreateUserRequest(MetabaseModel):
    """Request body for creating a user.

    Attributes:
        first_name: User's first name (required)
        last_name: User's last name (required)
        email: Email address (required)
        group_ids: Groups to add user to
        login_attributes: SSO login attributes
    """

    first_name: str
    last_name: str
    email: str
    group_ids: list[int] | None = None
    login_attributes: dict | None = None


class UpdateUserRequest(MetabaseModel):
    """Request body for updating a user."""

    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    is_superuser: bool | None = None
    group_ids: list[int] | None = None
    login_attributes: dict | None = None
