# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Target Ldap. Models package.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_target_ldap._models.config import FlextTargetLdapModelsConfig
    from flext_target_ldap._models.entities import FlextTargetLdapModelsEntities


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTargetLdapModelsConfig": ".config",
    "FlextTargetLdapModelsEntities": ".entities",
}
__all__ = ("FlextTargetLdapModelsConfig", "FlextTargetLdapModelsEntities")

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
