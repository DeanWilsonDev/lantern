FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates curl git rsync python3 python3-pip binutils file xz-utils \
        gcc-14 g++-14 ninja-build pkg-config make \
        libx11-dev libxext-dev libxrandr-dev libxcursor-dev libxfixes-dev libxi-dev libxss-dev libxtst-dev \
        libxkbcommon-dev libwayland-dev wayland-protocols libdecor-0-dev libegl-dev libgl-dev libgles-dev \
        libdrm-dev libgbm-dev libvulkan-dev \
        libasound2-dev libpulse-dev libpipewire-0.3-dev libdbus-1-dev libudev-dev \
        libfreetype-dev libharfbuzz-dev libpng-dev \
    && rm -rf /var/lib/apt/lists/* \
    && python3 -m pip install --break-system-packages --no-cache-dir 'cmake>=3.30'

ENV CC=gcc-14 CXX=g++-14 PATH=/root/.local/bin:$PATH
