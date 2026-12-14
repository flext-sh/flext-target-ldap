"""Internal runtime adapters for the target-ldap service facade.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from pathlib import Path

from flext_meltano import u

from flext_target_ldap import t


class FlextTargetLdapServiceRuntime:
    """Service-runtime adapters used by the target-ldap facade."""

    @staticmethod
    def normalize_flat_schema(
        schema: t.FlatContainerMapping,
    ) -> t.TargetLdap.MutableSchemaPayload:
        """Normalize a flat Singer schema to the LDAP runtime contract.

        Args:
            schema: Flat Singer schema mapping to normalize.

        Returns:
            The schema values normalized to the runtime payload types.

        """
        return {
            key: u.Cli.normalize_json_value(
                str(value) if isinstance(value, Path) else value,
            )
            for key, value in schema.items()
        }


__all__: list[str] = ["FlextTargetLdapServiceRuntime"]
