# USB 键盘还原（选学）。不想用命令行的同学直接用 流量还原器.html ① 即可。
# 用法：先用 tshark 取出每条 8 字节数据到 data.txt，再运行本脚本。
#   tshark -r key.pcap -T fields -e usb.capdata > data.txt
#   python usbkbd.py data.txt
# 只用标准库，不需要 pip 安装。
import sys
# HID Usage Table, Keyboard page (0x07): 0x04-0x1d a-z, 0x1e-0x27 1-9,0
norm = {}; shift = {}
for i in range(26):
    norm[0x04+i] = chr(ord('a')+i); shift[0x04+i] = chr(ord('A')+i)
for i, (n, s) in enumerate(zip("1234567890", "!@#$%^&*()")):
    norm[0x1e+i] = n; shift[0x1e+i] = s
extra = {0x28:('\n','\n'),0x2c:(' ',' '),0x2d:('-','_'),0x2e:('=','+'),0x2f:('[','{'),
         0x30:(']','}'),0x31:('\\','|'),0x33:(';',':'),0x34:("'",'"'),0x35:('`','~'),
         0x36:(',','<'),0x37:('.','>'),0x38:('/','?')}
for k,(n,s) in extra.items(): norm[k]=n; shift[k]=s
out = []
for line in open(sys.argv[1]):
    h = line.strip()
    if len(h) != 16: continue
    b = bytes.fromhex(h)
    mod, key = b[0], b[2]
    if key == 0: continue
    if key == 0x2a: out.append('<BS>'); continue
    sh = bool(mod & 0x22)
    out.append((shift if sh else norm).get(key, '<%02x>' % key))
print(''.join(out))
