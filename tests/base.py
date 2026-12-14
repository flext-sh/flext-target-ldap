"""Service base for flext-target-ldap tests.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
tests/base
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import override

from flext_tests import FlextTestsServiceBase

import tests
from tests import p


class TestsFlextTargetLdapServiceBase(FlextTestsServiceBase):
    """Target LDAP test service base with source and test settings namespaces."""

    # NOTE (multi-agent): flext-tests owns fetch_settings; this project
    # declares only its more-specific bootstrap settings type.
    @classmethod
    @override
    def runtime_bootstrap_options(cls) -> p.RuntimeBootstrapOptions:
        return tests.m.RuntimeBootstrapOptions(
            settings_type=tests.TestsFlextTargetLdapSettings
        )


s = TestsFlextTargetLdapServiceBase

__all__: list[str] = ["TestsFlextTargetLdapServiceBase", "s"]
