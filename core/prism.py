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

from palette.hues.wf_handle import WFHandleHue
from palette.hues.wf_provenance import WFProvenanceHue
from palette.hues.wf_search import WFSearchHue
from palette.hues.wf_select import WFSelectHue

from palette.hues.latest_mseed import SendLatestHue
from palette.hues.version_mseed import VersionMSeedHue

from palette.hues.document import DocumentHue

class Prism:

    def __init__(self, config, log, meta, prov):

        self.config = config
        self.log = log

        #
        # Concrete representations
        #
        self.wf_handle = WFHandleHue(meta)
        self.wf_provenance = WFProvenanceHue(prov)
        self.latest_mseed = SendLatestHue(log=log, config=config, meta=meta)
        self.version_mseed = VersionMSeedHue(log=log, config=config, meta=meta, prov=prov)
        self.wf_search = WFSearchHue(log=log, config=config, meta=meta, prov=prov)
        self.wf_select = WFSelectHue(log=log, config=config, meta=meta, prov=prov)
        self.document = DocumentHue(config)

        #
        # Domain defaults
        #
        self.defaults = {
            "metadata": self.wf_handle,
            "provenance": self.wf_provenance,
        }

    async def execute(self, handler, pid, handle, request_type,original_query=None ):

        #
        # Version
        #
        """
        if request_type.startswith("version="):
            version = request_type.split("/")[0].split("=")[1]
            hue = self.version_mseed
            return await hue.represent(handle, version)
        """
        if request_type.startswith("version="):

            parts = request_type.split("/")

            version = parts[0].split("=")[1]

            start = None
            end = None

            if "start" in parts and "end" in parts:
                start = parts[parts.index("start") + 1]
                end = parts[parts.index("end") + 1]

            return await self.version_mseed.represent(
                handle, version, start, end
            )

        #
        # Default domain representations
        #
        if request_type in self.defaults:
            hue = self.defaults[request_type]
            return await hue.represent(handle)

        #
        # Human documentation
        #
        if request_type == "document":
            return await self.document.represent()

        #
        # Special PID
        #
        if pid == "wf-search":
            return await self.wf_search.represent(request_type, original_query)

        if pid == "wf-select":
            return await self.wf_select.represent(request_type, original_query)

        #
        # Latest waveform
        #
        if request_type == "latest":
            hue = self.latest_mseed
            return await hue.represent(handle)

        #
        # Malformed request
        #
        handler.set_status(404)
        handler.write({"error": "Malformed request"})
        return None