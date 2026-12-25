"""Typed public fixtures for target-ldap tests.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
tests/conftest
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import os

import pytest
from flext_tests import FlextTestsDocker

from tests import FlextTargetLdapClient, c, m, p, settings, t, tm, u


@pytest.fixture
def ldap_settings_payload() -> t.TargetLdap.SettingsPayload:
    """Return the flat target payload derived from the production settings SSOT."""
    return u.Cli.JSON_MAPPING_ADAPTER.validate_python(
        settings.TargetLdap.model_dump(mode="json"),
    )


@pytest.fixture(scope="session")
def ldap_runtime() -> m.Tests.ContainerConfig:
    """Ensure the canonical shared LDAP runtime and return where it listens.

    The shared entry declares the container port; the returned target carries
    the host port Docker published for it.

    Returns:
        The resulting ``m.Tests.ContainerConfig``.

    """
    container_name = c.Tests.CONNECTIVITY_MARKER_CONTAINERS["ldap"]
    docker = FlextTestsDocker.shared(container_name)
    target = tm.not_none(docker.target_config)
    info = tm.ok(docker.execute())
    declared = tm.ok(
        docker.fetch_container_environment(container_name, ("LDAP_ADMIN_PASSWORD",))
    )
    os.environ["TEST_LDAP_ADMIN_PASSWORD"] = declared[
        "LDAP_ADMIN_PASSWORD"
    ].get_secret_value()
    host_port = tm.ok(u.Tests.resolve_host_port(info, tm.not_none(target.port)))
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
    payload[c.TargetLdap.KEY_HOST] = ldap_runtime.host
    payload[c.TargetLdap.KEY_PORT] = tm.not_none(ldap_runtime.port)
    # The production settings default base_dn/bind_dn/bind_password to ""
    # (per-deployment knobs); the shared runtime provisions its own identity,
    # so surface it like host/port. Anonymous binds cannot write entries.
    payload[c.TargetLdap.KEY_BASE_DN] = c.Tests.DOCKER_BASE_DN
    payload[c.TargetLdap.KEY_BIND_DN] = c.Tests.DOCKER_ADMIN_DN
    payload[c.TargetLdap.KEY_BIND_CREDENTIAL] = os.environ["TEST_LDAP_ADMIN_PASSWORD"]
    return u.Cli.JSON_MAPPING_ADAPTER.validate_python(payload)


@pytest.fixture
def ldap_client(
    ldap_settings_payload: t.TargetLdap.SettingsPayload,
) -> p.TargetLdap.Client:
    """Build the public client contract from production settings.

    Returns:
        The resulting ``p.TargetLdap.Client``.

    """
    return FlextTargetLdapClient(settings=ldap_settings_payload)


@pytest.fixture
def ldap_runtime_client(
    ldap_runtime_settings_payload: t.TargetLdap.SettingsPayload,
) -> p.TargetLdap.Client:
    """Build the public client contract for the shared LDAP runtime.

    Returns:
        The resulting ``p.TargetLdap.Client``.

    """
    return FlextTargetLdapClient(settings=ldap_runtime_settings_payload)


@pytest.fixture
def ldap_base_dn(ldap_runtime_settings_payload: t.TargetLdap.SettingsPayload) -> str:
    """Return the configured base DN, failing when runtime config is incomplete.

    Raises:
        ValueError: If settings.TargetLdap.base_dn must name the LDAP integration base.

    """
    base_dn = ldap_runtime_settings_payload.get(c.TargetLdap.KEY_BASE_DN)
    if not isinstance(base_dn, str) or not base_dn:
        msg = "settings.TargetLdap.base_dn must name the LDAP integration base"
        raise ValueError(msg)
    return base_dn
