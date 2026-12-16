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

## Booting LineageOS 18.1 on SM-G9009D (bring-up recipe, verified 2026-12-16)

SELinux is forced permissive in this branch. Bring-up only, not for release.

1. Kernel: `make ARCH=arm O=out CROSS_COMPILE=<arm-linux-androideabi-4.9>/bin/arm-linux-androideabi- lineage_k3gduosctc_defconfig`, then `make -j$(nproc) ... zImage`.
2. dt.img (QCDT v2, chipset 0xd808ff01) from the kctc dts:
   `for f in arch/arm/boot/dts/msm8974pro/msm8974pro-ac-sec-kctc-r*.dts; do out/scripts/dtc/dtc -p 1024 -O dtb -o out/dtb_kctc/$(basename $f .dts).dtb $f; done`
   `dtbTool -o out/dt_kctc.img -s 2048 -p out/scripts/dtc/ out/dtb_kctc/`
3. Ramdisk: take boot.img from the LineageOS 18.1 klte nightly zip and run `python3 g9009d-tools/unpack.py boot.img losx`.
4. Pack: `XCMD="zcache.enabled=1 zcache.compressor=lz4 buildvariant=userdebug androidboot.selinux=permissive" python3 g9009d-tools/pack.py out/arch/arm/boot/zImage losx/ramdisk.gz out/dt_kctc.img boot_los.img`
5. Install the LineageOS zip in TWRP 3.7.0_9 (klte), then flash `boot_los.img` to BOOT with `heimdall flash --BOOT boot_los.img`.
   The zip's own boot.img has a klte dt without a 9009D entry and fails with "could not do normal boot".
6. Recovery: pack the TWRP 3.7.0_9 klte ramdisk with the same kernel and dt.img, `XCMD="androidboot.bootdevice=msm_sdcc.1"`, and flash it to RECOVERY.
