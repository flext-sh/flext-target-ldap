# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Target Ldap. Utilities package.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_target_ldap._utilities.entries import FlextTargetLdapUtilitiesEntries
    from flext_target_ldap._utilities.service_runtime import (
        FlextTargetLdapServiceRuntime,
    )
    from flext_target_ldap._utilities.settings import FlextTargetLdapUtilitiesSettings


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTargetLdapServiceRuntime": ".service_runtime",
    "FlextTargetLdapUtilitiesEntries": ".entries",
    "FlextTargetLdapUtilitiesSettings": ".settings",
}
__all__ = (
    "FlextTargetLdapServiceRuntime",
    "FlextTargetLdapUtilitiesEntries",
    "FlextTargetLdapUtilitiesSettings",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
