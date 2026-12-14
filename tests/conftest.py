"""Typed public fixtures for target-ldap tests.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
tests/conftest
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from pathlib import Path

import pytest
from flext_tests import FlextTestsDocker

import tests
from flext_target_ldap import services
from tests import m, p, t


@pytest.fixture
def ldap_settings_payload() -> t.TargetLdap.SettingsPayload:
    """Return the flat target payload derived from the production settings SSOT."""
    return tests.u.Cli.JSON_MAPPING_ADAPTER.validate_python(
        tests.settings.TargetLdap.model_dump(mode="json"),
    )


@pytest.fixture(scope="session")
def ldap_runtime() -> m.Tests.ContainerConfig:
    """Ensure the canonical shared LDAP runtime and return where it listens.

    The shared entry declares the container port; the returned target carries
    the host port Docker published for it.

    Returns:
        The resulting ``m.Tests.ContainerConfig``.

    """
    container_name = tests.c.Tests.CONNECTIVITY_MARKER_CONTAINERS["ldap"]
    docker = FlextTestsDocker.shared(
        container_name,
        repository_root=Path(__file__).resolve().parents[2],
    )
    target = tests.tm.not_none(docker.target_config)
    info = tests.tm.ok(docker.execute())
    host_port = tests.tm.ok(
        tests.u.Tests.resolve_host_port(info, tests.tm.not_none(target.port))
    )
    return target.model_copy(update={"port": host_port})


@pytest.fixture
def ldap_runtime_settings_payload(
    ldap_settings_payload: t.TargetLdap.SettingsPayload,
    ldap_runtime: m.Tests.ContainerConfig,
) -> t.TargetLdap.SettingsPayload:
    """Bind production settings to the canonical shared LDAP endpoint.

    Returns:
        The resulting ``t.TargetLdap.SettingsPayload``.

    """
    payload: t.MutableJsonMapping = dict(ldap_settings_payload)
    payload[tests.c.TargetLdap.KEY_HOST] = ldap_runtime.host
    payload[tests.c.TargetLdap.KEY_PORT] = tests.tm.not_none(ldap_runtime.port)
    # The production settings default base_dn/bind_dn/bind_password to ""
    # (per-deployment knobs); the shared runtime provisions its own identity,
    # so surface it like host/port. Anonymous binds cannot write entries.
    payload[tests.c.TargetLdap.KEY_BASE_DN] = tests.c.Tests.DOCKER_BASE_DN
    payload[tests.c.TargetLdap.KEY_BIND_DN] = tests.c.Tests.DOCKER_ADMIN_DN
    payload[tests.c.TargetLdap.KEY_BIND_CREDENTIAL] = (
        tests.c.Tests.DOCKER_ADMIN_PASSWORD
    )
    return tests.u.Cli.JSON_MAPPING_ADAPTER.validate_python(payload)


@pytest.fixture
def ldap_client(
    ldap_settings_payload: t.TargetLdap.SettingsPayload,
) -> p.TargetLdap.Client:
    """Build the public client contract from production settings.

    Returns:
        The resulting ``p.TargetLdap.Client``.

    """
    return services.FlextTargetLdapClient(settings=ldap_settings_payload)


@pytest.fixture
def ldap_runtime_client(
    ldap_runtime_settings_payload: t.TargetLdap.SettingsPayload,
) -> p.TargetLdap.Client:
    """Build the public client contract for the shared LDAP runtime.

    Returns:
        The resulting ``p.TargetLdap.Client``.

    """
    return services.FlextTargetLdapClient(settings=ldap_runtime_settings_payload)


@pytest.fixture
def ldap_base_dn(ldap_runtime_settings_payload: t.TargetLdap.SettingsPayload) -> str:
    """Return the configured base DN, failing when runtime config is incomplete.

    Raises:
        ValueError: If settings.TargetLdap.base_dn must name the LDAP integration base.

    """
    base_dn = ldap_runtime_settings_payload.get(tests.c.TargetLdap.KEY_BASE_DN)
    if not isinstance(base_dn, str) or not base_dn:
        msg = "settings.TargetLdap.base_dn must name the LDAP integration base"
        raise ValueError(msg)
    return base_dn
