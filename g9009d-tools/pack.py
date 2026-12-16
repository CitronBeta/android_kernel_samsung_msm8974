import struct, hashlib, sys
kernel, ramdisk, dt, out = sys.argv[1:5]
tail = b'SEANDROIDENFORCE' if len(sys.argv) > 5 and sys.argv[5] == 'tag' else b''
import os
cmd = b'console=null androidboot.hardware=qcom user_debug=23 msm_rtb.filter=0x37 ehci-hcd.park=3' + (b' ' + os.environ['XCMD'].encode() if os.environ.get('XCMD') else b'')
page = 2048
k, r, t = (open(f, 'rb').read() for f in (kernel, ramdisk, dt))
h = hashlib.sha1()
for b in (k, r, b'', t):
    h.update(b); h.update(struct.pack('<I', len(b)))
hdr = b'ANDROID!' + struct.pack('<10I', len(k), 0x8000, len(r), 0x2000000, 0, 0xf00000, 0x1e00000, page, len(t), 0)
hdr += b'\0' * 16 + cmd.ljust(512, b'\0') + h.digest().ljust(32, b'\0') + b'\0' * 1024
pad = lambda b: b + b'\0' * (-len(b) % page)
open(out, 'wb').write(pad(hdr) + pad(k) + pad(r) + pad(t) + tail)
