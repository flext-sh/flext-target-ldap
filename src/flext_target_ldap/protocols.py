# AUTO-GENERATED FILE — Regenerate with: make check
"""Target LDAP protocol facade via MRO composition.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from flext_ldap import FlextLdapProtocols
from flext_meltano import FlextMeltanoProtocols

from flext_target_ldap._protocols import (
    FlextTargetLdapProtocolsBase,
    FlextTargetLdapProtocolsConfig,
    FlextTargetLdapProtocolsEntities,
)


class FlextTargetLdapProtocols(FlextMeltanoProtocols, FlextLdapProtocols):
    """MRO facade composing Meltano + LDAP protocol namespaces."""

    class TargetLdap(
        FlextTargetLdapProtocolsBase,
        FlextTargetLdapProtocolsConfig,
        FlextTargetLdapProtocolsEntities,
    ):
        """Target LDAP domain protocol namespace."""


p = FlextTargetLdapProtocols
__all__: list[str] = ["FlextTargetLdapProtocols", "p"]
