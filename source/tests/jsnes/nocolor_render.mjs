import {NES,Controller} from "jsnes";import fs from "fs";import {PNG} from "pngjs";
const rom=process.argv[2];let fb;const nes=new NES({onFrame:b=>{fb=b.slice()},onAudioSample:()=>{}});nes.loadROM(fs.readFileSync(rom,'binary'));
const m=nes.cpu.mem;const fr=n=>{for(let i=0;i<n;i++)nes.frame()};
fr(300);nes.buttonDown(1,Controller.BUTTON_START);fr(2);nes.buttonUp(1,Controller.BUTTON_START);
for(let f=0;f<600;f++){nes.frame();if(m[0x18]==5&&m[0x2C]==0)break;}
for(let f=0;f<900;f++){nes.frame();if(m[0x2C]==3)break;}fr(60);
const px=m[0x5B0],py=m[0x570];
function put(k,x,y,a){m[0x720+k]=0x96;m[0x520+k]=3;m[0x710+k]=x;m[0x6F0+k]=0;m[0x560+k]=y;m[0x700+k]=0;m[0x730+k]=0x73;m[0x740+k]=1;m[0x540+k]=a;for(const b of [0x660,0x670,0x680,0x690,0x6A0,0x6D0])m[b+k]=0;m[0x6B0+k]=0x80;}
for(let f=0;f<8;f++){[0,4,8,12].forEach((a,i)=>put(3+i,Math.max(24,px-48)+i*30,Math.max(40,py-50),a));nes.frame();}
const png=new PNG({width:256,height:240});for(let i=0;i<256*240;i++){png.data[i*4]=fb[i]&255;png.data[i*4+1]=(fb[i]>>8)&255;png.data[i*4+2]=(fb[i]>>16)&255;png.data[i*4+3]=255;}
fs.writeFileSync('/tmp/js2/nc.png',PNG.sync.write(png));
