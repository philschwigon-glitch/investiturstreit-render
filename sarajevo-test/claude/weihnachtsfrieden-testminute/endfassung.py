"""Concatenate one contiguous 30 fps timeline. Mux the master once to avoid AAC padding at cuts."""
import os,subprocess,sys,json
from pathlib import Path
out=Path(os.environ.get('FILMDIR','/workspace/film'))
def probe(p):
 return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration,r_frame_rate','-of','json',str(p)]))['streams']
def build(audio,target):
 last=0;segments=[]
 for f in sorted(out.glob('????-????.mp4')):
  a,b=map(int,f.stem.split('-'))
  assert last==a,(last,f)
  v=probe(f)[0]
  assert (v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']))==(1920,1080,'30/1',(b-a)*30),f
  segments.append("file '"+str(f.resolve())+"'");last=b
 assert last==1020,last
 listing=out/'film.txt';listing.write_text('\n'.join(segments)+'\n')
 subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(listing),'-i',audio,'-map','0:v','-map','1:a','-t','1020','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',target],check=True)
 print(len(segments),probe(target))
if __name__=='__main__':build(sys.argv[1],sys.argv[2])
