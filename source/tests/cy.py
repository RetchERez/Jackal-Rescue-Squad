from cynes import NES
import numpy as np
from PIL import Image
ROM='/home/claude/work/rom/jackal_ines1.nes'
A,B,SEL,START,UP,DOWN,LEFT,RIGHT=0x80,0x40,0x20,0x10,0x08,0x04,0x02,0x01  # cynes bit layout == game $04 layout
def mk(rom=ROM): return NES(rom)
def run(n,frames,btn=0):
    n.controller=btn
    f=None
    for _ in range(frames): f=n.step()
    return f
def shot(n,path):
    f=n.step(); Image.fromarray(f).resize((512,480),Image.NEAREST).save(path)
def ram(n,a,l=1): return [n[a+i] for i in range(l)]
