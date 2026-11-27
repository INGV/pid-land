#!/usr/bin/python3
"""
============
# LEGAL-INFO
============
# Disclaimer:
    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    any later version.
    This script is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY.

# Copyright:
    2023 Massimo Fares, INGV - Italy <massimo.fares@ingv.it>;
    EIDA Italia Team, INGV - Italy  <adaisacd.ont@ingv.it>

# License:
    GPLv3

# Platform:
    Linux

# Author:
    Massimo Fares, INGV - Italy <massimo.fares@ingv.it>
"""

from datetime import datetime

class Utils:

    # ---------------------------
    # Utils
    # ---------------------------
    def is_date_only(self, s):
        return s is not None and "T" not in s

    # ---------------------------
    # Time Handler
    # ---------------------------
    def normalize_time(self, t, is_end=False):
        """
        Accept:
        - YYYY-MM-DD
        - YYYY-MM-DDTHH:MM
        - YYYY-MM-DDTHH:MM:SS

        Return a coherent datetime
        """

        if "T" not in t:
            # only date
            if is_end:
                return datetime.fromisoformat(t + "T23:59:59")
            else:
                return datetime.fromisoformat(t + "T00:00:00")

        return datetime.fromisoformat(t)

        # ---------------------------
        # time-only
        # ---------------------------

    def _parse_time_only(self, t_str, base_day):
        # t_str tipo "10:00:00"
        h, m, s = map(float, t_str.split(":"))
        return base_day + h * 3600 + m * 60 + s