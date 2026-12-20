import sys
from nes_py import NESEnv
from PIL import Image
ROM='/home/claude/work/rom/jackal_ines1.nes'
A,B,SEL,START,UP,DOWN,LEFT,RIGHT=1,2,4,8,16,32,64,128
def mk(rom=ROM):
    e=NESEnv(rom); e.reset(); return e
def run(e,n,btn=0):
    for _ in range(n): e.step(btn)
def shot(e,path):
    Image.fromarray(e.screen).resize((512,480),Image.NEAREST).save(path)
