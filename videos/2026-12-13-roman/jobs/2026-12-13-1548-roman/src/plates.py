from pathlib import Path
import sys,time
from PIL import Image,ImageDraw
B=Path(__file__).resolve().parents[1];P=B/'.renders/public';T=P/'plates';T.mkdir(exist_ok=True,parents=True);sys.path.insert(0,str(B/'.vendor'))
import moderngl as gl
ctx=gl.create_standalone_context(require=330);prog=ctx.program(vertex_shader='''#version 330
void main(){vec2 vert=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(2.*vert-1.,0.,1.);}''',fragment_shader=(B/'src/space.frag').read_text('utf-8-sig'))
fbo=ctx.simple_framebuffer((1080,2160),components=3);fbo.use();vao=ctx.vertex_array(prog,[]);t=time.time()
def frame(f):
 prog['f'].value=float(f);vao.render(gl.TRIANGLES,vertices=3);im=Image.frombytes('RGB',fbo.size,fbo.read(components=3,alignment=1));im.save(T/f'{f}.jpg',quality=96,subsampling=0);return im
if 'retouch' in sys.argv:
 for f in [*range(78),*range(168,255),*range(316,410)]:frame(f)
elif 'all' in sys.argv:
 for f in [*range(410),410,807,1140,1380,*range(1625,1800)]:
  if 'skip' in sys.argv and (T/f'{f}.jpg').is_file():continue
  frame(f)
  if f%40==0:print(f,'elapsed',round(time.time()-t,2),flush=True)
else:
 out=Image.new('RGB',(1250,1500))
 for i,f in enumerate([0,33,54,102,154,186,246,271,312,328,374,1650,1695,1741,1795]):
  im=frame(f).resize((250,500),Image.Resampling.LANCZOS);ImageDraw.Draw(im).text((2,10),str(f),fill='yellow');out.paste(im,(i%5*250,i//5*500))
 out.save(B/'frames/plates.jpg',quality=95);print(time.time()-t)

