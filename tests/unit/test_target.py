"""Observable behavior of the public target-ldap service and console script.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
tests/unit/test_target
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import flext_infra

import flext_target_ldap
import tests
from flext_target_ldap import services
from tests import c, t


class TestsFlextTargetLdapTarget:
    """Behavior contract for the target service and its Singer CLI."""

    @staticmethod
    def run_console(message_lines: str) -> int:
        """Run the installed console script on the given stdin lines.

        Returns:
            The console script exit code.

        """
        result = tests.u.Cli.run(
            [c.Tests.CONSOLE_SCRIPT],
            tests.m.Cli.RunRequest(
                input_data=message_lines,
                remove_env_keys=("PYTHONPATH",),
                check=False,
            ),
        )
        return tests.tm.ok(result).outcome.raw_return_code

    @staticmethod
    def test_target_declares_its_name() -> None:
        """Test the service carries the canonical target name."""
        tests.tm.that(tests.FlextTargetLdap().target_name, eq=c.TargetLdap.TARGET_NAME)

    @staticmethod
    def test_sink_factory_builds_the_singer_drain_sink(
        ldap_settings_payload: t.TargetLdap.SettingsPayload,
    ) -> None:
        """Test the declared sink factory builds the Singer drain sink."""
        sink = tests.FlextTargetLdap.sink_factory(
            stream_name="users",
            schema={"properties": {"dn": {"type": "string"}}},
            target_config=ldap_settings_payload,
        )
        tests.tm.that(sink, is_=flext_target_ldap.FlextTargetLdapSinger.Sink)

    @staticmethod
    def test_deleted_record_without_identity_fails_observably(
        ldap_settings_payload: t.TargetLdap.SettingsPayload,
    ) -> None:
        """Test a deleted record without identity fails before any write."""
        sink = services.FlextTargetLdapSinks.runtime_sink(
            stream_name="users",
            schema={},
            target_config=ldap_settings_payload,
            directory=services.FlextTargetLdapClient(settings=ldap_settings_payload),
        )
        record: t.TargetLdap.RecordPayload = {"_sdc_deleted_at": True}
        result = sink.process_record(record, {})
        identity_label = tests.u.TargetLdap.entry_profile("users").identity_label
        tests.tm.that(tests.tm.fail(result), has=f"No {identity_label} found")

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.slow
    def test_record_without_stream_exits_non_zero() -> None:
        """Test a RECORD without ``stream`` fails the run."""
        exit_code = TestsFlextTargetLdapTarget.run_console(
            '{"type": "RECORD", "record": {"username": "nobody"}}\n',
        )
        tests.tm.that(exit_code, eq=1)

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.slow
    def test_malformed_line_exits_non_zero() -> None:
        """Test a line that is not JSON fails the run."""
        exit_code = TestsFlextTargetLdapTarget.run_console("not a singer message\n")
        tests.tm.that(exit_code, eq=1)

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.slow
    def test_non_mapping_record_exits_non_zero() -> None:
        """Test a RECORD whose ``record`` is not a mapping fails the run."""
        exit_code = TestsFlextTargetLdapTarget.run_console(
            '{"type": "RECORD", "stream": "users", "record": ["nobody"]}\n',
        )
        tests.tm.that(exit_code, eq=1)
