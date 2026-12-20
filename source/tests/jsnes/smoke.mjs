import {NES,Controller} from "jsnes";import fs from "fs";import {PNG} from "pngjs";
function mk(rom){let fb=null;const nes=new NES({onFrame:b=>{fb=b.slice();},onAudioSample:()=>{}});nes.loadROM(fs.readFileSync(rom,'binary'));return {nes,fb:()=>fb};}
const B={A:Controller.BUTTON_A,B:Controller.BUTTON_B,START:Controller.BUTTON_START,UP:Controller.BUTTON_UP,DOWN:Controller.BUTTON_DOWN,LEFT:Controller.BUTTON_LEFT,RIGHT:Controller.BUTTON_RIGHT};
function press(nes,btns){for(const k in B){btns.includes(k)?nes.buttonDown(1,B[k]):nes.buttonUp(1,B[k]);}}
function run(e,n){for(let i=0;i<n;i++)e.nes.frame();}
const m=(e,a)=>e.nes.cpu.mem[a];
function save(e,name){const png=new PNG({width:256,height:240});const f=e.fb();for(let i=0;i<256*240;i++){png.data[i*4]=f[i]&255;png.data[i*4+1]=(f[i]>>8)&255;png.data[i*4+2]=(f[i]>>16)&255;png.data[i*4+3]=255;}fs.writeFileSync(name,PNG.sync.write(png));}
function labels(e){let c=0;for(let i=0;i<64;i++){if(m(e,0x201+i*4)==0xFF&&m(e,0x200+i*4)<0xEF)c++;}return c;}
function boot(rom,lv){const e=mk(rom);run(e,300);press(e.nes,['START']);run(e,2);press(e.nes,[]);
 for(let f=0;f<600;f++){e.nes.frame();if(m(e,0x18)==5&&m(e,0x2C)==0)break;}
 e.nes.cpu.mem[0x30]=lv;for(let f=0;f<900;f++){e.nes.frame();if(m(e,0x2C)==3)break;}run(e,60);return e;}
const rom=process.argv[2];let out=[];
for(let lv=0;lv<6;lv++){const e=boot(rom,lv);const ok=m(e,0x30)==lv&&m(e,0x18)==5&&m(e,0x2C)==3;
 let r=[];for(const role of [1,2,3]){e.nes.cpu.mem[0x90]=role;run(e,8);r.push([role,labels(e),m(e,0x93)]);}
 e.nes.cpu.mem[0x90]=1;run(e,5);save(e,`/tmp/js2/s${lv+1}.png`);
 // random-input soak
 let seed=lv+1,rnd=()=>{seed=(seed*1103515245+12345)&0x7fffffff;return seed/0x7fffffff;};
 const sets=[['UP'],['UP'],['UP','RIGHT'],['UP','LEFT'],['B'],['A'],['UP','B'],['DOWN'],[],['RIGHT','B'],['LEFT','B']];
 let bad=0,maxl=0,btn=[],gcs=5;for(let f=0;f<3000;f++){if(f%15==0)btn=sets[Math.floor(rnd()*sets.length)];press(e.nes,f%4==0?btn.concat(['B']):btn);
   if(f%250==0){e.nes.cpu.mem[0x90]=1+Math.floor(rnd()*3);e.nes.cpu.mem[0x31]=9;}e.nes.frame();const l=labels(e);maxl=Math.max(maxl,l);if(l>1)bad++;if(m(e,0x18)!=5)break;}
 out.push(`stage ${lv+1} loaded=${ok} labels/glyph ${JSON.stringify(r)} soak maxlabels=${maxl} >1:${bad} gcs=${m(e,0x18)}`);}
console.log(out.join('\n'));
