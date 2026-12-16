import struct, sys
d = open(sys.argv[1],'rb').read()
magic, ver, n = struct.unpack('<4sII', d[:12])
print(sys.argv[1], magic, 'version', ver, 'count', n)
step = {1:20, 2:24, 3:32}.get(ver, 24)
for i in range(n):
    f = struct.unpack('<%dI' % (step//4), d[12+i*step:12+(i+1)*step])
    print(' '.join(hex(x) for x in f))
