# Maintainer: Zen Wen <zen.8841@gmail.com>
# Contributor: Kristopher James Kent <kris@kjkent.dev>

pkgname='imsprog'
_pkgname='IMSProg'
pkgver=1.9.2
pkgrel=2
arch=('x86_64')
url="https://github.com/bigbigmdm/IMSProg"
license=('GPL-3.0-only')
depends=('libusb' 'qt6-base' 'hicolor-icon-theme' 'libftdi' 'libgcc_s.so' 'libstdc++.so')
makedepends=('cmake' 'ninja' 'qt6-tools')
optdepends=(
  "ezp-chip-data-editor: QT based editor chip database for EZP2019, EZP2019+, EZP2020, EZP2023, EZP2025, MinPro programmer devices"
  "sfp-master: SFP-module programmer for CH341a devices"
)
provides=(imsprog-programmer imsprog-editor imsprog-database-update)
conflicts=(${pkgname} imsprog-programmer imsprog-editor imsprog-database-update)
pkgdesc="Software for CH341A/CH347T/FT232H-based programmers to work with I2C, SPI and MicroWire EEPROM/Flash chips"
source=("${pkgname}-v${pkgver}.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0f7e15303a8ef0a4f64201f707b8374dcd8f3be6bfd1c70d6f63423229a4e7fd')

build() {
  cd "${srcdir}/${_pkgname}-${pkgver}"
  # see：https://wiki.archlinux.org/title/CMake_package_guidelines
  cmake -S . \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -B build \
    -G Ninja \
    -Wno-author

  ninja -C build
}

package() {
  cd "${srcdir}/${_pkgname}-${pkgver}"
  install -Dm0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  DESTDIR="${pkgdir}" ninja -C build install
}
