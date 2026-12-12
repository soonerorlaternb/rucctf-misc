# USB 鼠标还原（选学，需 pip install pillow）。不想用命令行的同学直接用 流量还原器.html ② 即可。
# 用法：先用 tshark 取出每条 4 字节数据到 data.txt，再运行本脚本，输出两张图（左键 _btn1、右键 _btn2）。
#   tshark -r mice.pcap -T fields -e usb.capdata > data.txt
#   python usbmouse.py data.txt out
import sys
from PIL import Image, ImageDraw
def s8(v): return v - 256 if v > 127 else v
x = y = 0; pts = {0: [], 1: [], 2: []}
for line in open(sys.argv[1]):
    h = line.strip()
    if len(h) < 6: continue
    b = bytes.fromhex(h)
    x += s8(b[1]); y += s8(b[2])
    pts.setdefault(b[0], []).append((x, y))
for btn in (1, 2):
    P = pts.get(btn, [])
    if not P: continue
    xs = [p[0] for p in P]; ys = [p[1] for p in P]
    mx, my = min(xs), min(ys)
    W, H = max(xs) - mx + 21, max(ys) - my + 21
    im = Image.new('L', (W, H), 255); d = ImageDraw.Draw(im)
    for px, py in P:
        d.ellipse([px-mx+8, py-my+8, px-mx+12, py-my+12], fill=0)
    im.save(sys.argv[2] + '_btn%d.png' % btn); print(btn, len(P), W, H)
