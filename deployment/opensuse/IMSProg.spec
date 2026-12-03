# spec file for package IMSProg
#
# Copyright (c) 2026 SUSE LLC
#

Name:           IMSProg
Version:        1.9.1
Release:        0
Summary:        IMSProg CH341A Programmer
%if 0%{?suse_version} >= 1600
SourceLicense:  GPL-2.0-or-later AND GPL-3.0-or-later AND LGPL-2.1-only AND BSD-1-Clause
%endif
License:        GPL-3.0-or-later AND LGPL-2.1-only
URL:            https://github.com/bigbigmdm/IMSProg
Source0:        v%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig

# =========================================================
# Qt Linguist (lrelease)
# =========================================================

%if 0%{?fedora} || 0%{?rhel}
BuildRequires:  qt6-qttools-devel
%endif

%if 0%{?suse_version}
BuildRequires:  qt6-linguist-devel
%endif

# =========================================================
# openSUSE
# =========================================================
%if 0%{?suse_version}

BuildRequires:  qt6-base-devel
BuildRequires:  qt6-tools-devel
BuildRequires:  libusb-1_0-devel
BuildRequires:  libftdi1-devel

# Leap 15.x ships GCC 7 which is too old for Qt6/std::filesystem

%if 0%{?sle_version}
BuildRequires:  gcc13
BuildRequires:  gcc13-c++
%endif

%if 0%{?is_opensuse}
%if 0%{?suse_version} < 1600
BuildRequires:  gcc13
BuildRequires:  gcc13-c++
%endif
%endif

%endif

# =========================================================
# Fedora / RHEL
# =========================================================
%if 0%{?fedora} || 0%{?rhel}

BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  libusb1-devel

# Required by Qt6/OpenGL
BuildRequires:  mesa-libGL-devel

%endif

# =========================================================
# Mageia
# =========================================================
%if 0%{?mageia}

BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6OpenGL)

# Qt tools / lrelease
BuildRequires:  qt6-qttools

# USB
BuildRequires:  lib64usb1.0-devel
BuildRequires:  libftdi1-devel

%endif

%description
I2C, SPI and MicroWire EEPROM/Flash chip programmer
for CH341A / CH347T / FT232H devices.

IMSProg is a free EEPROM/Flash programmer utility
based on QHexEdit2 and SNANDer.

%prep
%setup -q

# =========================================================
# Mageia Qt6 compatibility fixes
# =========================================================

%if 0%{?mageia}

# Mageia Qt6 packages do not provide Qt6LinguistTools CMake module.
# Generate .qm files manually using lrelease.

find . -name CMakeLists.txt -exec \
    sed -i '/find_package(Qt6LinguistTools/d' {} \;

# Disable all Qt translation macros

find . -name CMakeLists.txt -exec \
    sed -i 's/qt_add_translations/# qt_add_translations/g' {} \;

find . -name CMakeLists.txt -exec \
    sed -i 's/qt_add_translation/# qt_add_translation/g' {} \;

find . -name CMakeLists.txt -exec \
    sed -i 's/qt_create_translation/# qt_create_translation/g' {} \;

%endif

# =========================================================
# Qt Linguist
# =========================================================

# Universal Qt6/Qt5 lrelease detection

LRELEASE_BIN=$(which lrelease6 \
    || which lrelease-qt6 \
    || which lrelease-qt5 \
    || which lrelease)

if [ -n "$LRELEASE_BIN" ]; then
    find . -name "*.ts" -exec "$LRELEASE_BIN" {} \;
else
    echo "ERROR: lrelease not found!"
    exit 1
fi

%build

# =========================================================
# GCC compatibility
# =========================================================

# Leap 15.x ships GCC 7 which is too old for Qt6/std::filesystem

%if 0%{?sle_version}
export CC=gcc-13
export CXX=g++-13
%endif

%if 0%{?is_opensuse}
%if 0%{?suse_version} < 1600
export CC=gcc-13
export CXX=g++-13
%endif
%endif

# GCC 15 compatibility

export CFLAGS="%{optflags} -Wno-error=return-type"
export CXXFLAGS="%{optflags} -Wno-error=return-type"

# Force modern C++ standard

export CXXFLAGS="$CXXFLAGS -std=c++17"

# =========================================================
# IMSProg Editor
# =========================================================

pushd IMSProg_editor

%cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_CXX_STANDARD=17 \
    -DCMAKE_INSTALL_SYSCONFDIR=%{_sysconfdir}

%cmake_build

popd

# =========================================================
# IMSProg Programmer
# =========================================================

pushd IMSProg_programmer

%cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_CXX_STANDARD=17 \
    -DCMAKE_INSTALL_SYSCONFDIR=%{_sysconfdir}

%cmake_build

popd

# =========================================================
# IMSProg Database Updater
# =========================================================

pushd IMSProg_database_update

%cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_CXX_STANDARD=17 \
    -DCMAKE_INSTALL_SYSCONFDIR=%{_sysconfdir}

%cmake_build

popd

%install

# =========================================================
# IMSProg Editor
# =========================================================

pushd IMSProg_editor
%cmake_install
popd

# =========================================================
# IMSProg Programmer
# =========================================================

pushd IMSProg_programmer
%cmake_install
popd

# =========================================================
# IMSProg Database Updater
# =========================================================

pushd IMSProg_database_update
%cmake_install
popd

# =========================================================
# Files
# =========================================================

%files

%license LICENSE

%doc README.md

# ---------------------------------------------------------
# Binaries
# ---------------------------------------------------------

%{_bindir}/IMSProg
%{_bindir}/IMSProg_editor
%{_bindir}/IMSProg_database_update

# ---------------------------------------------------------
# Desktop files
# ---------------------------------------------------------

%{_datadir}/applications/*.desktop

# ---------------------------------------------------------
# AppStream metadata
# ---------------------------------------------------------

%{_datadir}/metainfo/*.xml

# ---------------------------------------------------------
# Icons / Pixmaps
# ---------------------------------------------------------

%{_datadir}/pixmaps/*.png

# ---------------------------------------------------------
# Application data
# ---------------------------------------------------------

%{_datadir}/imsprog/

# ---------------------------------------------------------
# Documentation / man pages
# ---------------------------------------------------------

%{_datadir}/doc/imsprog/
%{_datadir}/man/man1/IMSProg*.1*

# ---------------------------------------------------------
# Udev rules
# ---------------------------------------------------------

%{_udevrulesdir}/71-CH341.rules

%changelog

