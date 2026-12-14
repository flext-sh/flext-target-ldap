"""End-to-end persistence through the public target-ldap stream sink.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
tests/unit/test_integration
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from uuid import uuid4

import flext_infra

import tests
from flext_target_ldap import services
from tests import p, t


class TestsFlextTargetLdapIntegration:
    """Observable target-to-LDAP persistence contract."""

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.docker
    @flext_infra.FlextInfraTestRunner.nodes.mark.integration
    def test_users_record_is_added_modified_and_deleted(
        ldap_runtime_settings_payload: t.TargetLdap.SettingsPayload,
        ldap_runtime_client: p.TargetLdap.Client,
        ldap_base_dn: str,
    ) -> None:
        """Test a user record is added, modified on repeat, then deleted."""
        profile = tests.u.TargetLdap.entry_profile("users")
        identifier = f"flext-target-ldap-{uuid4().hex}"
        dn = f"{profile.rdn_attribute}={identifier},{ldap_base_dn}"
        record: t.TargetLdap.RecordPayload = dict.fromkeys(
            profile.field_mapping, identifier
        )
        sink = services.FlextTargetLdapSinks.runtime_sink(
            stream_name="users",
            schema={},
            target_config=ldap_runtime_settings_payload,
            directory=ldap_runtime_client,
        )
        created = False
        try:
            tests.tm.ok(sink.process_record(record, {}))
            created = True
            tests.tm.ok(sink.process_record(record, {}))

            found = ldap_runtime_client.search_entry(
                base_dn=ldap_base_dn,
                search_filter=f"({profile.rdn_attribute}={identifier})",
                attributes=(profile.rdn_attribute,),
            )
            tests.tm.that(len(tests.tm.ok(found)), eq=1)
            tests.tm.that(found.value[0].dn_str, eq=dn)

            tests.tm.ok(sink.process_record({**record, "_sdc_deleted_at": True}, {}))
            created = False
            absent = ldap_runtime_client.search_entry(
                base_dn=ldap_base_dn,
                search_filter=f"({profile.rdn_attribute}={identifier})",
                attributes=(profile.rdn_attribute,),
            )
            tests.tm.that(tests.tm.ok(absent), empty=True)
        finally:
            if created:
                tests.tm.ok(ldap_runtime_client.delete_entry(dn))
