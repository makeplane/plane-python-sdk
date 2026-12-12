"""Member models for api_v2; `Member` backs both `ProjectMembers` and `WorkspaceMembers`
(structurally identical schemas)."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict
from typing_extensions import TypedDict


class MemberUser(TypedDict, total=False):
    """Expanded roster user. Email may be absent for the current caller."""

    __pydantic_config__ = ConfigDict(extra="allow")

    id: str
    display_name: str
    first_name: str
    last_name: str
    avatar: str | None
    avatar_url: str | None
    email: str
    is_bot: bool


class Member(BaseModel):
    """A roster row. `role` is a slug from `role_ref` -- context-correct
    (workspace `"member"` vs project `"contributor"`, custom roles, `"owner"`);
    null only for legacy rows."""

    model_config = ConfigDict(extra="allow")

    id: str
    member_id: str | None = None
    role: str | None = None
    role_value: int | None = None
    is_active: bool | None = None
    member: MemberUser | None = None


class CreateProjectMember(BaseModel):
    """POST body to add a member to a project. The golden names no required
    field, but `member_id` is what makes the call meaningful."""

    model_config = ConfigDict(extra="ignore")

    member_id: str | None = None
    role: str | None = None


class UpdateProjectMember(BaseModel):
    """PATCH body -- change a project member's role. v2 has no PUT."""

    model_config = ConfigDict(extra="ignore")

    member_id: str | None = None
    role: str | None = None
    role_id: str | None = None


class UpdateWorkspaceMember(BaseModel):
    """PATCH body identifying the workspace role by UUID."""

    model_config = ConfigDict(extra="ignore")

    role_id: str


class WorkspaceRoleChangeTarget(BaseModel):
    membership_id: str
    role_id: str


class WorkspaceMemberRemove(BaseModel):
    """POST body for `WorkspaceMembers.remove` (v1 parity) -- removes by email,
    not by member row id; `remove_seat` additionally frees the license seat."""

    model_config = ConfigDict(extra="ignore")

    email: str
    remove_seat: bool = False
