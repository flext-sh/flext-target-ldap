# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Target Ldap.services package.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_target_ldap.services.client import FlextTargetLdapClient
    from flext_target_ldap.services.sinks import FlextTargetLdapSinks


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTargetLdapClient": ".client",
    "FlextTargetLdapSinks": ".sinks",
}
__all__ = ("FlextTargetLdapClient", "FlextTargetLdapSinks")

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
