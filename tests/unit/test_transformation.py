"""Tests for data transformation engine.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import tests


class TestsFlextTargetLdapTransformation:
    """Behavior contract for test_transformation."""

    @staticmethod
    def test_transformation_rule_creation() -> None:
        """Test transformation rule creation."""
        rule = tests.m.TargetLdap.TransformationRule(
            name="test_rule",
            pattern="orclUser",
            replacement="person",
            enabled=True,
        )
        tests.tm.that(rule.name, eq="test_rule")
        tests.tm.that(rule.enabled, truth=True)
        tests.tm.that(rule.pattern, eq="orclUser")
        tests.tm.that(rule.replacement, eq="person")
