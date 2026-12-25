"""Console entry point for flext-target-ldap.

Drains the Singer message stream from stdin through the target service's
``cli_main`` provided by ``FlextMeltanoTargetServiceBase``.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_target_ldap import FlextTargetLdap

if TYPE_CHECKING:
    from collections.abc import Sequence


def main(args: Sequence[str] | None = None) -> int:
    """Run the target-ldap Singer CLI.

    Args:
        args: CLI arguments: ``--config FILE``; ``sys.argv`` when omitted.

    Returns:
        0 once every record is stored, 1 when a message or a store fails, 2 for
        wrong usage.

    """
    exit_code: int = FlextTargetLdap().cli_main(args)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())


__all__: list[str] = ["main"]
