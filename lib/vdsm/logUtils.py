# SPDX-FileCopyrightText: oVirt Developers
# SPDX-License-Identifier: GPL-2.0-or-later

"""
This module is left behind as a proxy to the relocated logutils module.
The two proxy functions have been referenced in logger.conf, therefore,
any user that may have customized the logger.conf, would not get the updated
version with the new references.

TODO: The configuration in these specific entries in the logger.config.in
should be drop, letting the application define them (without exposing this
to users).
"""

# pylint: disable=unused-import
from vdsm.common.logutils import (  # noqa: F401
    TimezoneFormatter,
    UserGroupEnforcingHandler,
)
