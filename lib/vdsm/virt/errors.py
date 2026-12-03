# SPDX-FileCopyrightText: oVirt Developers
# SPDX-License-Identifier: GPL-2.0-or-later

"""
Internal errors.

For public error see lib.vdsm.common.exception.
"""

# pylint: disable=unused-import
from vdsm.common.errors import (  # noqa: F401
    Base,
)


class StorageUnavailableError(Exception):
    pass
