"""Observable behavior of the public target-ldap client contract.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
tests/unit/test_client
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from uuid import uuid4

import flext_infra

import tests
from tests import p, t


class TestsFlextTargetLdapClient:
    """Behavior contract for the public client factory."""

    @staticmethod
    def test_client_reflects_production_settings(
        ldap_client: p.TargetLdap.Client,
    ) -> None:
        """Test client reflects production settings."""
        configured = tests.settings.TargetLdap
        tests.tm.that(ldap_client.host, eq=configured.host)
        tests.tm.that(ldap_client.port, eq=configured.port)
        tests.tm.that(ldap_client.bind_dn, eq=configured.bind_dn)
        tests.tm.that(ldap_client.password, eq=configured.bind_password)
        tests.tm.that(ldap_client.use_ssl, eq=configured.use_ssl)
        tests.tm.that(ldap_client.timeout, eq=configured.timeout)

    @staticmethod
    def test_server_uri_reflects_production_settings(
        ldap_client: p.TargetLdap.Client,
    ) -> None:
        """Test server uri reflects production settings."""
        configured = tests.settings.TargetLdap
        scheme = "ldaps" if configured.use_ssl else "ldap"
        tests.tm.that(
            ldap_client.server_uri,
            eq=f"{scheme}://{configured.host}:{configured.port}",
        )

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.docker
    @flext_infra.FlextInfraTestRunner.nodes.mark.integration
    def test_connect_and_disconnect_reach_configured_runtime(
        ldap_runtime_client: p.TargetLdap.Client,
    ) -> None:
        """Test connect and disconnect reach configured runtime."""
        connected = ldap_runtime_client.connect()
        tests.tm.ok(connected)
        tests.tm.ok(connected.value)

        disconnected = ldap_runtime_client.disconnect()
        tests.tm.ok(disconnected)
        tests.tm.ok(disconnected.value)

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.docker
    @flext_infra.FlextInfraTestRunner.nodes.mark.integration
    def test_entry_lifecycle_is_observable_in_configured_runtime(
        ldap_runtime_client: p.TargetLdap.Client,
        ldap_base_dn: str,
    ) -> None:
        """Test entry lifecycle is observable in configured runtime."""
        identifier = f"flext-target-ldap-{uuid4().hex}"
        dn = f"uid={identifier},{ldap_base_dn}"
        created = False
        try:
            added = ldap_runtime_client.add_entry(
                dn=dn,
                object_classes=("inetOrgPerson", "person", "top"),
                attributes={"cn": identifier, "sn": identifier},
            )
            tests.tm.ok(added)
            created = True

            changes: t.Ldap.OperationAttributes = {"mail": f"{identifier}@flext.local"}
            modified = ldap_runtime_client.modify_entry(dn=dn, changes=changes)
            tests.tm.ok(modified)

            found = ldap_runtime_client.search_entry(
                base_dn=ldap_base_dn,
                search_filter=f"(uid={identifier})",
                attributes=("cn", "mail"),
            )
            tests.tm.ok(found)
            entries = found.value
            tests.tm.that(len(entries), eq=1)
            tests.tm.that(entries[0].dn_str, eq=dn)

            deleted = ldap_runtime_client.delete_entry(dn)
            tests.tm.ok(deleted)
            created = False

            absent = ldap_runtime_client.search_entry(
                base_dn=ldap_base_dn,
                search_filter=f"(uid={identifier})",
                attributes=("cn",),
            )
            tests.tm.ok(absent)
            tests.tm.that(absent.value, empty=True)
        finally:
            if created:
                tests.tm.ok(ldap_runtime_client.delete_entry(dn))
