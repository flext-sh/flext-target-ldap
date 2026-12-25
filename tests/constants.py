"""Module skeleton for TestsFlextTargetLdapConstants.

Test constants for flext-target-ldap.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import ClassVar

from flext_tests import FlextTestsConstants

from tests import FlextTargetLdapConstants


class TestsFlextTargetLdapConstants(FlextTargetLdapConstants, FlextTestsConstants):
    """Test constants for flext-target-ldap."""

    class Tests(FlextTestsConstants.Tests):
        """Target LDAP-specific test constants."""

        EXPECTED_DATA_COUNT: ClassVar[int] = 3
        # Console script declared in ``pyproject.toml`` ``[project.scripts]``.
        CONSOLE_SCRIPT: ClassVar[str] = "flext-target-ldap"
        # Base DN fixed by sink scenarios that never reach a directory.
        SAMPLE_BASE_DN: ClassVar[str] = "dc=example,dc=com"

        # Identity provisioned by the shared LDAP test container
        # (its compose file ``LDAP_BASE_DN`` /
        # ``LDAP_ADMIN_PASSWORD`` / healthcheck bind DN); mirrors the
        # flext-ldap ``c.Tests.DOCKER_*`` constants for the same
        # container.
        DOCKER_BASE_DN: ClassVar[str] = "dc=flext,dc=local"
        DOCKER_ADMIN_DN: ClassVar[str] = "cn=admin,dc=flext,dc=local"


c = TestsFlextTargetLdapConstants
__all__: list[str] = ["TestsFlextTargetLdapConstants", "c"]
