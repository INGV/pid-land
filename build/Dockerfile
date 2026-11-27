
#
#============
# LEGAL-INFO
#============
# Disclaimer:
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU General Public License as published by
#    the Free Software Foundation, either version 3 of the License, or
#    any later version.
#    This script is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY.
#
# Copyright:
#    2023 Massimo Fares, INGV - Italy <massimo.fares@ingv.it>;
#    EIDA Italia Team, INGV - Italy  <adaisacd.ont@ingv.it>
#
# License:
#    GPLv3
#
# Platform:
#    Linux
#
# Author:
#    Massimo Fares, INGV - Italy <massimo.fares@ingv.it>
#

# docker build -t base-landing:1.4 .

# Dockerized base for PID-LAND
# Ubuntu 24.04 LTS / Python 3

FROM ubuntu:24.04

LABEL maintainer="massimo.fares@ingv.it"

ARG PUID=1000
ARG PGID=1000
ARG USER=sysop

# System dependencies and development tools
RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        python3 \
        python3-pip \
        python3-dev \
        python3-venv \
        ca-certificates \
        libxml2-dev \
        libxslt1-dev \
        libz-dev \
        libssl-dev \
        pkg-config \
        git \
        vim \
        wget \
        rsync \
        net-tools \
        iputils-ping \
        sudo \
        nano \
        procps \
        less \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Non-root user
RUN usermod -l ${USER} ubuntu && \
    groupmod -n ${USER} ubuntu && \
    usermod -d /home/${USER} -m ${USER}
# RUN getent group ${PGID} || groupadd -g ${PGID} ${USER}
# RUN id -u ${USER} >/dev/null 2>&1 || useradd -u ${PUID} -g ${PGID} -m -s /bin/bash ${USER}

# Python dependencies installed in the container system environment
COPY requirements.txt /tmp/requirements.txt

RUN python3 -m pip install \
        --break-system-packages \
        --no-cache-dir \
        -r /tmp/requirements.txt && \
    python3 -m pip check && \
    rm /tmp/requirements.txt

# Application and archive directories
RUN mkdir -p /usr/src/code /var/lib/archive && \
    chown -R ${USER}:${USER} /usr/src/code /var/lib/archive

# Application paths
ENV PYTHONPATH="/usr/src/code:/usr/src/code/palette"

WORKDIR /usr/src/code

EXPOSE 8888

USER ${USER}

# Application startup remains controlled by Docker Compose
# CMD ["python3", "pid_land.py"]
