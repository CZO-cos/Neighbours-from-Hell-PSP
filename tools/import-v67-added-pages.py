#!/usr/bin/env python3
"""Import locally owned original WC animations into a separate candidate; no media bundled."""
from pathlib import Path
import sys, re, struct, zlib, xml.etree.ElementTree as ET
from PIL import Image
root=Path(sys.argv[1]); src=Path(sys.argv[2]); out=Path(sys.argv[3])/'actions_v44';out.mkdir(parents=True,exist_ok=True)
def xml(p):
 b=p.read_bytes()
 try:s=b.decode('utf-8-sig')
 except:s=b.decode('utf-16' if b[:2] in (b'\xff\xfe',b'\xfe\xff') else 'cp1252')
 return ET.fromstring('<root>'+re.sub(r'<\?xml.*?\?>','',s,flags=re.S)+'</root>')
def neighbor(p):return next(o for o in xml(p).findall('.//object') if o.get('name')=='neighbor')
def read_tga(p):
 b=p.read_bytes();idn,cm,typ=b[:3];w,h,dep,desc=struct.unpack_from('<HHBB',b,12);n=w*h;k=dep//8;pos=18+idn
 if cm or typ not in (2,10) or dep not in (16,24,32):return Image.open(p).convert('RGBA')
 if typ==2:raw=b[pos:pos+n*k]
 else:
  raw=bytearray()
  while len(raw)<n*k:
   a=b[pos];pos+=1;c=(a&127)+1
   if a&128:raw.extend(b[pos:pos+k]*c);pos+=k
   else:raw.extend(b[pos:pos+c*k]);pos+=c*k
 if k==2:
  rgba=bytearray()
  for (v,) in struct.iter_unpack('<H',raw):
   if desc&15==4:rgba.extend((((v>>8)&15)*17,((v>>4)&15)*17,(v&15)*17,((v>>12)&15)*17))
   else:rgba.extend((((v>>11)&31)*255//31,((v>>5)&63)*255//63,(v&31)*255//31,255))
  im=Image.frombytes('RGBA',(w,h),bytes(rgba))
 else:im=Image.frombytes('RGB' if k==3 else 'RGBA',(w,h),bytes(raw),'raw','BGR' if k==3 else 'BGRA').convert('RGBA')
 if not desc&32:im=im.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 if desc&16:im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 return im

spec=[("level_fitness","neighbor","skate1"),("level_laundry","bal/dove","sit"),("level_laundry","bal/clothes_food","ms"),("level_DIY","bas/water","ms"),("level_DIY","kit/heater_hot","ms"),("level_hunter","lir/phono_open","ms"),("level_hunter","lir/phono_play","ms")]
header=src/'action_assets_v41.h';timing=src/'action_timing_v41.h';sizes=src/'action_page_sizes_v44.h'
s=header.read_text(); st=sizes.read_text()
frame_part=s.split('static const NfhActionFrame action_frames_v41[]={',1)[1].split('};',1)[0]
already='{"level_fitness","neighbor","skate1",9901,14,1}' in s
start=len(re.findall(r'\{[^{}]+\}',frame_part));pageidx=len(re.findall(r'\d+',st.split('[]={',1)[1]))
if already: start,pageidx=9901,455
frames=[];clips=[];new_sizes=[]
def pow2(n,minval):return max(minval,1<<(n-1).bit_length())
for ep,ob,an in spec:
 assert already or ('{"%s","%s","%s",'%(ep,ob,an)) not in s
 epdir=root/'gamedata'/ep
 def getobj(p):return next(o for o in xml(p).findall('.//object') if o.get('name')==ob)
 offset={f.get('image').lower():tuple(map(int,f.get('offset','0/0').split('/'))) for f in getobj(epdir/'gfxdata.xml').findall('.//file') if f.get('image')}
 gfx=root/'gfxdata'/ob
 files={p.name.lower():p for p in gfx.iterdir()}
 a=next(a for a in getobj(epdir/'anims.xml').findall('animation') if a.get('name')==an)
 im=Image.new('RGBA',(512,512));x=y=row=mx=my=0;mapping={}
 def flush():
  global pageidx,im,x,y,row,mx,my
  if not mx:return
  tw,th=pow2(mx,16),pow2(my,8);pixels=im.crop((0,0,tw,th)).tobytes();linear=bytearray()
  for i in range(0,len(pixels),4):
   r,g,b,a0=pixels[i:i+4];linear.extend(struct.pack('<H',(r>>4)|((g>>4)<<4)|((b>>4)<<8)|((a0>>4)<<12)))
  stride=tw*2;packed=b''.join(linear[(by+j)*stride+bx:(by+j)*stride+bx+16] for by in range(0,th,8) for bx in range(0,stride,16) for j in range(8))
  z=zlib.compress(packed,9);f=out/f'a{pageidx:04}.p44';assert not f.exists();f.write_bytes(struct.pack('<4sHHII',b'P44A',tw,th,len(z),zlib.crc32(packed))+z)
  new_sizes.append(len(packed));pageidx+=1;im=Image.new('RGBA',(512,512));x=y=row=mx=my=0
 seq=[]
 for f in a.findall('frame'):
  k=f.get('gfx','').lower()
  if not k:seq.append((-1,0,0,0,0,0,0));continue
  if k not in mapping:
   raw=read_tga(files[k]);raw=raw.resize(((raw.width+1)//2,(raw.height+1)//2),Image.Resampling.LANCZOS);w,h=raw.size
   if x+w>512:x=0;y+=row;row=0
   if y+h>512:flush()
   assert w<=512 and h<=512
   im.alpha_composite(raw,(x,y));mapping[k]=(pageidx,x,y,w,h,*offset[k]);mx=max(mx,x+w);my=max(my,y+h);x+=w;row=max(row,h)
  seq.append(mapping[k])
 flush()
 frames.extend(seq);clips.append((ep,ob,an,start,len(seq),int(a.get('type')=="loop")));start+=len(seq)
frows=',\n'.join('{'+','.join(map(str,r))+'}' for r in frames)
crows=',\n'.join('{"%s","%s","%s",%d,%d,%d}'%r for r in clips)
if already:
 for row in frows.splitlines(): assert row.rstrip(',') in s
 for row in crows.splitlines(): assert row.rstrip(',') in s
 assert sizes.read_text().endswith(','+','.join(map(str,new_sizes))+'};\n')
else:
 s=s.replace('};\ntypedef struct { const char *episode,*object,*name; unsigned start,n; int loop;} NfhActionClip;',',\n'+frows+'};\ntypedef struct { const char *episode,*object,*name; unsigned start,n; int loop;} NfhActionClip;')
 s=s.replace('};\ntypedef struct {const char *name;short x,y,w,h;} NfhIntentArt;',',\n'+crows+'};\ntypedef struct {const char *name;short x,y,w,h;} NfhIntentArt;')
 assert crows in s and frows in s
 header.write_text(s)
 t=timing.read_text();timing.write_text(t[:t.rfind('};')]+',\n'+',\n'.join('{"%s","%s","%s",%d}'%(r[0],r[1],r[2],r[4]) for r in clips)+'};\n')
 sizes.write_text(st[:st.rfind('};')]+','+','.join(map(str,new_sizes))+'};\n')
print(clips,new_sizes)
