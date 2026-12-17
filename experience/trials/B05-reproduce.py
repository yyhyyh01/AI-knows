import json,sys,subprocess,tempfile,pathlib,io,os,traceback,importlib.metadata as md,hashlib,struct,sqlite3,zipfile
import numpy as np,pandas as pd,cv2,torch,trimesh
from PIL import Image
from openpyxl import Workbook,load_workbook
from pypdf import PdfWriter,PdfReader
from bs4 import BeautifulSoup
from safetensors.torch import save as stsave,load as stload
from moviepy import ColorClip
from decimal import Decimal
from collections import Counter
D=pathlib.Path(__file__).parent
cases=[]; rejected=[]
# Each test runs in an isolated directory. FFmpeg return codes and output streams are measured, never assumed.
def ff(*args):
 return subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*args],capture_output=True,text=True)
def ok(*args):
 r=ff(*args)
 if r.returncode: raise RuntimeError(r.stderr)
 return r
def probe(path,*args):
 r=subprocess.run(['ffprobe','-v','error',*args,'-of','json',str(path)],capture_output=True,text=True,check=True);return json.loads(r.stdout)
def video(path='in.mp4'):
 ok('-f','lavfi','-i','color=red:s=64x64:r=12:d=1','-c:v','libx264','-pix_fmt','yuv420p',path)
def wav(path='a.wav',rate=48000):
 ok('-f','lavfi','-i',f'sine=frequency=440:sample_rate={rate}:duration=1','-c:a','pcm_s16le',path)
def test(topic,domain,title,expected,remedy,limits,code,reference):
 try:
  with tempfile.TemporaryDirectory() as d:
   old=os.getcwd();os.chdir(d)
   try:
    ns=dict(globals());exec(code,ns);bad,good=ns['bad'],ns['good']
   finally:os.chdir(old)
  if bad==expected or good!=expected: raise AssertionError(f'bad={bad!r}, good={good!r}, expected={expected!r}')
  row=dict(topic=topic,domain=domain,title=title,expected=expected,observed=bad,corrected=good,remedy=remedy,limits=limits,reproduce=code,reference=reference)
  json.dumps(row,allow_nan=False);cases.append(row);print('PASS',topic,repr(bad),'->',repr(good),flush=True)
 except Exception as e:
  rejected.append(dict(topic=topic,title=title,error=traceback.format_exc()));print('REJECT',topic,str(e),flush=True)
F='FFmpeg local CLI execution; tiny synthetic inputs; no target-player acceptance.'
O='Synthetic local library test; no production data or application GUI acceptance.'
G='Synthetic mesh or asset-format test; no target game-engine acceptance.'
test('ffmpeg','film','Optional missing audio stream makes unconditional mapping fail',True,'When audio is optional, map 0:a? and verify the required video stream exists.',F,"""video(); bad=ff('-i','in.mp4','-map','0:v','-map','0:a','-c','copy','bad.mp4').returncode==0
r=ff('-i','in.mp4','-map','0:v','-map','0:a?','-c','copy','good.mp4'); good=r.returncode==0 and len(probe('good.mp4','-select_streams','v','-show_streams')['streams'])==1""",'ffmpeg -h full; stream mapping')
test('stream-copy-muxing','film','Video filter cannot be used with stream copy',True,'When the delivery requires scaling, decode/filter/re-encode and verify resolution; do not claim stream-copy preservation.',F,"""video(); bad=ff('-i','in.mp4','-vf','scale=32:32','-c:v','copy','bad.mp4').returncode==0
ok('-i','in.mp4','-vf','scale=32:32','-c:v','libx264','good.mp4'); s=probe('good.mp4','-show_streams')['streams'][0];good=(s['width'],s['height'])==(32,32)""",'ffmpeg -h full; filters and stream copy')
test('ffprobe','film','Matroska stream nb_frames is unavailable without counting frames',12,'Use -count_frames and nb_read_frames if frame count is not stored; decoding may be expensive.',F,"""video();ok('-i','in.mp4','-c','copy','in.mkv'); s=probe('in.mkv','-select_streams','v','-show_entries','stream=nb_frames')['streams'][0];bad=int(s.get('nb_frames',0)) if s.get('nb_frames','N/A')!='N/A' else 0
good=int(probe('in.mkv','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames')['streams'][0]['nb_read_frames'])""",'ffprobe -h full; -count_frames')
test('subtitle-extraction','film','MP4 mov_text packets cannot be stream-copied to SRT',True,'Decode and encode as SRT for a text sidecar; validate cue content and timing.',F,"""video();pathlib.Path('a.srt').write_text('1\\n00:00:00,000 --> 00:00:00,900\\nhello\\n');ok('-i','in.mp4','-i','a.srt','-map','0:v','-map','1:s','-c:v','copy','-c:s','mov_text','s.mp4');bad=ff('-i','s.mp4','-map','0:s:0','-c:s','copy','bad.srt').returncode==0
ok('-i','s.mp4','-map','0:s:0','-c:s','srt','good.srt');good='hello' in pathlib.Path('good.srt').read_text()""",'ffmpeg -h muxer=srt; subtitle codec compatibility')
test('webm','film','H.264 bitstream is rejected by WebM muxer',True,'Encode a WebM-compatible codec such as VP9 if transcoding is allowed; verify container and codec.',F,"""video();bad=ff('-i','in.mp4','-c','copy','bad.webm').returncode==0
ok('-i','in.mp4','-c:v','libvpx-vp9','-b:v','0','-crf','35','good.webm');good=probe('good.webm','-show_streams')['streams'][0]['codec_name']=='vp9'""",'ffmpeg -h muxer=webm')
test('h-264','film','Standard yuv420p H.264 output loses alpha channel',True,'If transparency is required, choose a tested alpha-preserving format; PNG frame output verified here, not an alpha video codec.',F,"""Image.new('RGBA',(64,64),(255,0,0,0)).save('in.png');ok('-loop','1','-i','in.png','-t','0.2','-c:v','libx264','-pix_fmt','yuv420p','bad.mp4');ok('-i','bad.mp4','-frames:v','1','bad.png');bad=Image.open('bad.png').convert('RGBA').getpixel((0,0))[3]==0
ok('-i','in.png','-frames:v','1','-pix_fmt','rgba','good.png');good=Image.open('good.png').convert('RGBA').getpixel((0,0))[3]==0""",'ffmpeg -h encoder=libx264; -pix_fmts')
test('aac','film','AAC encoder rejects unsupported explicitly requested sample rate',True,'Use a supported sample rate such as 48000 Hz and verify output stream metadata.',F,"""wav();bad=ff('-i','a.wav','-c:a','aac','-ar','12345','bad.m4a').returncode==0
ok('-i','a.wav','-c:a','aac','-ar','48000','good.m4a');good=probe('good.m4a','-show_streams')['streams'][0]['sample_rate']=='48000'""",'ffmpeg -h encoder=aac')
test('audio-drift','film','Wrong raw PCM sample-rate declaration doubles duration',1.0,'Carry sample rate in the raw input manifest; provide the real rate before -i.',F,"""wav();ok('-i','a.wav','-f','s16le','a.pcm');ok('-f','s16le','-ar','24000','-ac','1','-i','a.pcm','bad.wav');ok('-f','s16le','-ar','48000','-ac','1','-i','a.pcm','good.wav');bad=float(probe('bad.wav','-show_format')['format']['duration']);good=float(probe('good.wav','-show_format')['format']['duration'])""",'ffmpeg -h demuxer=s16le')
test('flac','film','Forcing s16 before FLAC encoding loses low-level 24-bit samples',True,'Preserve source bit depth and verify decoded PCM; lossless codec does not undo prior quantization.',F,"""pcm=np.array([1,-1,257,-257,65537,-65537],dtype='<i4');pathlib.Path('a.raw').write_bytes((pcm<<8).tobytes());ok('-f','s32le','-ar','48000','-ac','1','-i','a.raw','-c:a','flac','-sample_fmt','s16','bad.flac');ok('-f','s32le','-ar','48000','-ac','1','-i','a.raw','-c:a','flac','-sample_fmt','s32','good.flac');ok('-i','bad.flac','-f','s32le','bad.raw');ok('-i','good.flac','-f','s32le','good.raw');bad=pathlib.Path('bad.raw').read_bytes()==pathlib.Path('a.raw').read_bytes();good=pathlib.Path('good.raw').read_bytes()==pathlib.Path('a.raw').read_bytes()""",'ffmpeg -h encoder=flac')
test('opencv','film','cv2.imwrite returns false when parent directory is missing',True,'Create the intended output directory, check the return value, and reopen the written image.',O,"""a=np.zeros((4,4,3),np.uint8);bad=bool(cv2.imwrite('missing/a.png',a));pathlib.Path('missing').mkdir();good=bool(cv2.imwrite('missing/a.png',a)) and cv2.imread('missing/a.png').shape==a.shape""",'cv2.imwrite local API')
test('moviepy','film','ColorClip with duration but no fps cannot write a video',True,'Specify fps in write_videofile or set a clip fps; inspect generated frame count.',O,"""c=ColorClip((32,32),color=(255,0,0),duration=1)
try: c.write_videofile('bad.mp4',logger=None);bad=True
except (AttributeError,ValueError,TypeError):bad=False
c.write_videofile('good.mp4',fps=8,codec='libx264',audio=False,logger=None);good=int(probe('good.mp4','-show_streams')['streams'][0]['nb_frames'])==8;c.close()""",'moviepy ColorClip.write_videofile local API')
test('safetensors','film','Shared tensor storage is rejected by safetensors direct serialization',True,'For independent tensors where alias identity is not required, clone one before serialization; tied weights need model-aware save/load.',O,"""a=torch.arange(4);d={'a':a,'b':a.view(4)}
try: stsave(d);bad=True
except RuntimeError:bad=False
r=stload(stsave({'a':a,'b':a.clone()}));good=torch.equal(r['a'],a) and torch.equal(r['b'],a)""",'safetensors.torch.save local API')
test('pytorch','film','view fails on noncontiguous transposed tensor',True,'Use reshape when a copy is acceptable; verify logical element order.',O,"""a=torch.arange(6).reshape(2,3).t()
try:a.view(-1);bad=True
except RuntimeError:bad=False
good=a.reshape(-1).tolist()==[0,3,1,4,2,5]""",'torch.Tensor.view local API')
test('numpy','office','Saving an object array cannot be loaded with allow_pickle=False',True,'Use a non-object representation for simple text arrays; do not enable pickle for untrusted files.',O,"""a=np.array(['A','B'],dtype=object);np.save('bad.npy',a)
try:np.load('bad.npy',allow_pickle=False);bad=True
except ValueError:bad=False
np.save('good.npy',a.astype(str));good=np.load('good.npy',allow_pickle=False).tolist()==['A','B']""",'numpy.load local API')
test('pandas','office','GroupBy first can combine values from different input rows', [1,None], 'If the first physical row is intended, use nth(0) rather than per-column first non-null aggregation.',O,"""d=pd.DataFrame({'g':['a','a'],'x':[1,None],'y':[None,2]});v=d.groupby('g').first().iloc[0];bad=[None if pd.isna(v[k]) else int(v[k]) for k in ['x','y']];v=d.groupby('g').nth(0).iloc[0];good=[None if pd.isna(v[k]) else int(v[k]) for k in ['x','y']]""",'pandas GroupBy.first and nth local APIs')
test('openpyxl','office','Styled empty cells inflate max_row beyond data rows',2,'Define row-presence using required data columns rather than worksheet max_row; validate sparse sheets.',O,"""w=Workbook();s=w.active;s.append(['id']);s.append([1]);s['A100'].number_format='0.00';w.save('a.xlsx');s=load_workbook('a.xlsx').active;bad=s.max_row;good=sum(1 for (v,) in s.iter_rows(min_col=1,max_col=1,values_only=True) if v is not None)""",'openpyxl Worksheet.max_row local API')
test('pypdf','office','Password-protected PDF cannot expose page text before authorized decryption',True,'Use the known authorized password and check decrypt status before accessing pages.',O,"""w=PdfWriter();w.add_blank_page(width=72,height=72);w.encrypt('fixture-password');w.write('a.pdf');r=PdfReader('a.pdf')
try:bad=len(r.pages)==1
except Exception:bad=False
r=PdfReader('a.pdf');good=bool(r.decrypt('fixture-password')) and len(r.pages)==1""",'pypdf PdfReader.decrypt local API; synthetic PDF and known password')
test('html','office','HTML text extraction without separator joins adjacent labels', 'A B','Use explicit separator when visible block boundaries should be retained; this is not full browser layout extraction.',O,"""s=BeautifulSoup('<div>A</div><div>B</div>','html.parser');bad=s.get_text(strip=True);good=s.get_text(separator=' ',strip=True)""",'BeautifulSoup.get_text local API')
test('json','office','Decimal monetary value fails default JSON serialization',True,'Use a documented decimal-string field and decode as Decimal; do not implicitly cast to float.',O,"""v=Decimal('123456789012345.67')
try:json.dumps({'amount':v});bad=True
except TypeError:bad=False
r=json.loads(json.dumps({'amount':str(v)}));good=Decimal(r['amount'])==v""",'Python json and decimal local APIs')
test('etl','office','SQLite TEXT column sorts numeric amounts lexicographically',[2,10,100],'Validate input and convert to numeric storage before numeric ordering; CAST here only on known valid integer strings.',O,"""c=sqlite3.connect(':memory:');c.execute('create table t(v text)');c.executemany('insert into t values(?)',[('2',),('10',),('100',)]);bad=[int(x[0]) for x in c.execute('select v from t order by v')];good=[int(x[0]) for x in c.execute('select v from t order by cast(v as integer)')]""",'SQLite ORDER BY / CAST local SQL')
test('office-open-xml','office','Truncated XLSX ZIP is not a usable document even with correct extension',True,'Validate the package as ZIP and reopen through a workbook parser before declaring delivery successful.',O,"""w=Workbook();w.active['A1']='ok';w.save('good.xlsx');p=pathlib.Path('good.xlsx');pathlib.Path('bad.xlsx').write_bytes(p.read_bytes()[:-50]);bad=zipfile.is_zipfile('bad.xlsx');good=zipfile.is_zipfile(p) and load_workbook(p).active['A1'].value=='ok'""",'Python zipfile and openpyxl load_workbook local APIs')
test('deduplication','office','Dropping duplicate records ignores different casing when case-insensitive identity is required',1,'Normalize case under the documented identifier policy before deduplicating; preserve display value.',O,"""d=pd.DataFrame({'key':['AbC','abc']});bad=len(d.drop_duplicates('key'));good=len(d.assign(norm=d.key.str.casefold()).drop_duplicates('norm'))""",'pandas drop_duplicates and str.casefold local APIs')
test('external-workbooks','office','Formula cell stores an external workbook reference rather than a computed value',True,'Detect and flag unresolved external references; use a verified input snapshot or a calculation engine with authorized source access.',O,"""w=Workbook();w.active['A1']='=[other.xlsx]Sheet1!A1';w.save('a.xlsx');f=load_workbook('a.xlsx').active['A1'].value;c=load_workbook('a.xlsx',data_only=True).active['A1'].value;bad=isinstance(c,(int,float));good='[other.xlsx]' in f and c is None""",'openpyxl formula versus data_only load; detection only, no resolution claimed')
test('data-entry','office','Excel cell text containing illegal control code is rejected',True,'Validate disallowed XML control codes; replace or remove only according to data policy and report any changes.',O,"""w=Workbook()
try:w.active['A1']='a\\x00b';bad=True
except Exception as e:bad=False if type(e).__name__=='IllegalCharacterError' else None
w.active['A1']='ab';w.save('a.xlsx');good=load_workbook('a.xlsx').active['A1'].value=='ab'""",'openpyxl IllegalCharacterError local API')
test('gltf','game','GLTF JSON alone cannot load when external buffer is absent',True,'Deliver the complete multi-file glTF export or a self-contained GLB; reopen exported scene.',G,"""s=trimesh.Scene(trimesh.creation.box());files=trimesh.exchange.gltf.export_gltf(s);name=next(k for k in files if k.endswith('.gltf'));pathlib.Path(name).write_bytes(files[name])
try:trimesh.load(name,force='scene');bad=True
except Exception:bad=False
for k,v in files.items():pathlib.Path(k).write_bytes(v)
good=len(trimesh.load(name,force='scene').geometry)==1""",'trimesh.exchange.gltf.export_gltf local API')
test('3d-model-generation','game','Zero-area triangle survives raw mesh creation',True,'Validate face area and remove degenerate faces when topology policy allows; do not assume constructor guarantees valid geometry.',G,"""m=trimesh.Trimesh(vertices=[[0,0,0],[1,0,0],[2,0,0],[0,1,0]],faces=[[0,1,2],[0,1,3]],process=False);bad=bool((m.area_faces>0).all());m.update_faces(m.nondegenerate_faces());good=len(m.faces)==1 and bool((m.area_faces>0).all())""",'trimesh.Trimesh.nondegenerate_faces local API')
test('materials','game','Material alpha factor alone does not specify blended glTF rendering',True,'Set explicit alphaMode BLEND when transparency is intended; inspect exported material metadata. Sorting and engine rendering need separate tests.',G,"""from trimesh.visual.material import PBRMaterial
from trimesh.visual.texture import TextureVisuals
def material(mode):
 m=trimesh.creation.box();m.visual=TextureVisuals(uv=np.zeros((len(m.vertices),2)),material=PBRMaterial(baseColorFactor=[255,255,255,128],alphaMode=mode));b=m.export(file_type='glb');n=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+n])['materials'][0]
bad=material('OPAQUE').get('alphaMode')=='BLEND';good=material('BLEND').get('alphaMode')=='BLEND'""",'trimesh PBRMaterial / GLB JSON chunk')
test('tga','game','RGB conversion before TGA export destroys alpha',0,'Preserve RGBA input for alpha-bearing TGA and reopen to verify channel.',G,"""a=Image.new('RGBA',(4,4),(255,0,0,0));a.convert('RGB').save('bad.tga');a.save('good.tga');bad=Image.open('bad.tga').convert('RGBA').getpixel((0,0))[3];good=Image.open('good.tga').convert('RGBA').getpixel((0,0))[3]""",'Pillow TGA plugin local API')
test('texture-maps','game','Normal-map green channel convention mismatch reverses signed Y', 191,'Convert Y convention by inverting the green channel only when source and target conventions differ; verify on known normal samples.',G,"""im=Image.new('RGB',(1,1),(128,64,255));im.save('a.png');a=np.array(Image.open('a.png'));bad=int(a[0,0,1]);a[:,:,1]=255-a[:,:,1];Image.fromarray(a).save('good.png');good=Image.open('good.png').getpixel((0,0))[1]""",'Pillow and numpy channel transform; no shader rendering')
test('missing-model','game','Relative asset paths fail when import runs from a different working directory',True,'Resolve paths against the asset manifest/project root, not the process cwd; verify file load.',G,"""root=pathlib.Path.cwd();(root/'assets').mkdir();trimesh.creation.box().export(root/'assets'/'a.obj');(root/'build').mkdir();os.chdir(root/'build')
try:trimesh.load('assets/a.obj');bad=True
except Exception:bad=False
good=len(trimesh.load(root/'assets'/'a.obj',force='mesh').faces)==12""",'trimesh.load local API; process cwd fixture')
test('script-compilation-error','game','Python byte compilation alone misses missing runtime name',True,'Add isolated runtime smoke tests after syntax compilation; fixture is Python tooling, not a game script engine.',O,"""import py_compile
p=pathlib.Path('a.py');p.write_text('print(undefined_name)');py_compile.compile(str(p),doraise=True);bad=subprocess.run([sys.executable,str(p)],capture_output=True).returncode==0;p.write_text('undefined_name=7\\nprint(undefined_name)');good=subprocess.run([sys.executable,str(p)],capture_output=True).stdout.strip()==b'7'""",'Python py_compile / subprocess')
test('javascript','game','JavaScript Array.sort without comparator sorts numbers as strings',[2,10,100],'Use numeric comparator when numeric order is required; run actual JS runtime regression.',O,"""def node(s):return json.loads(subprocess.run(['node','-e',s],capture_output=True,text=True,check=True).stdout)
bad=node('console.log(JSON.stringify([100,2,10].sort()))');good=node('console.log(JSON.stringify([100,2,10].sort((a,b)=>a-b)))')""",'Node Array.sort runtime')
test('asset-pipeline','game','Case-sensitive asset path mismatch breaks file resolution on Linux',True,'Use exact case in asset manifests and validate on target filesystem; case-insensitive systems may hide this error.',G,"""pathlib.Path('Hero.obj').write_text('v 0 0 0\\n');bad=pathlib.Path('hero.obj').is_file();good=pathlib.Path('Hero.obj').is_file()""",'local filesystem path resolution')
test('game-compilation','game','Compiler rejects missing include path even when header exists',True,'Pass the correct include directory to the compiler and verify the resulting binary; fixture uses C++ CLI not engine build.',O,"""pathlib.Path('inc').mkdir();pathlib.Path('inc/value.h').write_text('#define VALUE 7\\n');pathlib.Path('main.cpp').write_text('#include <value.h>\\nint main(){return VALUE==7?0:1;}\\n');bad=subprocess.run(['g++','main.cpp','-o','bad'],capture_output=True).returncode==0;r=subprocess.run(['g++','-Iinc','main.cpp','-o','good'],capture_output=True);good=r.returncode==0 and subprocess.run(['./good']).returncode==0""",'g++ local CLI')
packages=['numpy','pandas','openpyxl','opencv-python','torch','trimesh','Pillow','pypdf','beautifulsoup4','safetensors','moviepy']
env={'python':sys.version.split()[0],'sqlite':sqlite3.sqlite_version,**{p:md.version(p) for p in packages},'ffmpeg':subprocess.check_output(['ffmpeg','-version'],text=True).splitlines()[0],'node':subprocess.check_output(['node','--version'],text=True).strip(),'g++':subprocess.check_output(['g++','--version'],text=True).splitlines()[0]}
(D/'results.json').write_text(json.dumps({'environment':env,'cases':cases,'rejected':rejected},ensure_ascii=False,indent=2)+'\n');print('SUMMARY',len(cases),len(rejected),Counter(c['domain'] for c in cases))
