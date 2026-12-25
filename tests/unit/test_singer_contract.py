"""target-ldap runs the contract of every FLEXT Singer target.

Copyright (c) 2026 Marlon Santa Cruz. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from flext_tests import FlextTestsSingerTargetContract

from tests import main, u

if TYPE_CHECKING:
    from pathlib import Path

    from tests import t


class TestsFlextTargetLdapSingerContract(FlextTestsSingerTargetContract):
    """Without a directory server the command fails and returns no position."""

    @staticmethod
    @override
    def main(args: t.StrSequence) -> int:
        return main(args)

    @staticmethod
    @override
    def arguments(directory: Path) -> t.StrSequence:
        config = directory / "config.json"
        config.write_text(
            u.Cli.json_dumps({"host": "127.0.0.1", "port": 1}).unwrap(), "utf-8"
        )
        return ["--config", str(config)]

    @staticmethod
    @override
    def stored(directory: Path) -> int:
        _ = directory
        return 0
