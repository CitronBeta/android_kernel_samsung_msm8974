# SM-G9009D (k3gduosctc) kernel based on LineageOS msm8974

- Base: LineageOS/android_kernel_samsung_msm8974, branch lineage-18.1 (3.4.113)
- Defconfig: arch/arm/configs/lineage_k3gduosctc_defconfig
- Reference: Samsung official source G9009DKEU1CQB1
  https://archive.org/details/sm-g9009d-chn-mm-opensource
- Toolchain used: arm-linux-androideabi-4.9 (shipped in Samsung's source)
- Build:
    mkdir out
    make ARCH=arm O=out CROSS_COMPILE=<toolchain>/arm-linux-androideabi- lineage_k3gduosctc_defconfig
    make -j$(nproc) ARCH=arm O=out CROSS_COMPILE=<toolchain>/arm-linux-androideabi- zImage
- Status: builds; not yet tested on hardware.
