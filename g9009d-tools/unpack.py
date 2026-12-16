import struct, sys, os
fn = sys.argv[1]; out = sys.argv[2]
d = open(fn,'rb').read()
assert d[:8]==b'ANDROID!', d[:8]
ks,ka,rs,ra,ss,sa,ts,page,dts,_,ver = struct.unpack('<11I', d[8:52])
name = d[48:64].split(b'\0')[0]; cmd = d[64:576].split(b'\0')[0].decode(errors='replace')
r = lambda n: (n + page - 1)//page*page
ko = page; ro = ko + r(ks); so = ro + r(rs); do = so + r(ss)
print('kernel_size', ks, 'kernel_addr', hex(ka))
print('ramdisk_size', rs, 'ramdisk_addr', hex(ra))
print('second_size', ss, 'second_addr', hex(sa), 'tags_addr', hex(ts))
print('page_size', page, 'dt_size', dts, 'name', name)
base = ka - 0x8000
print('=> base', hex(base), 'kernel_offset 0x8000', 'ramdisk_offset', hex(ra-base), 'second_offset', hex(sa-base), 'tags_offset', hex(ts-base))
print('cmdline:', cmd)
end = do + r(dts)
print('image end', end, 'file size', len(d), 'trailer', d[end:][:32])
os.makedirs(out, exist_ok=True)
open(out+'/kernel','wb').write(d[ko:ko+ks])
open(out+'/ramdisk.gz','wb').write(d[ro:ro+rs])
if dts: open(out+'/dt.img','wb').write(d[do:do+dts])
