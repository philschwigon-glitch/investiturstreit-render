"""Verlustfreie Ausschnitte an Szenengrenzen. Der Zeitcode bezieht sich auf das Original."""
from endfassung import *
def chapter(audio,dst,start,stop):
 files=[];cursor=start
 for f in sorted(out.glob('????-????.mp4')):
  a,b=map(int,f.stem.split('-'))
  if a<start or a>=stop:continue
  assert a==cursor,f
  cursor=b
  if b>stop:
   short=out/f'cut-{a}-{stop}.mp4'
   subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(f),'-frames:v',str(round(30*(stop-a))),'-an','-c:v','libx264','-preset','veryfast','-crf','12','-g','60','-bf','2',str(short)],check=True)
   f=short
  files.append("file '"+str(f.resolve())+"'")
 assert cursor>=stop,cursor
 listing=out/f'{start}.txt'
 listing.write_text('\n'.join(files)+'\n')
 subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',str(listing),'-ss',str(start),'-i',audio,'-map','0:v','-map','1:a','-t',str(stop-start),'-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',dst],check=True)
 v=probe(dst);print(v);assert int(v[0]['nb_frames'])==round(30*(stop-start))
if __name__=='__main__':chapter(*sys.argv[1:3],*map(float,sys.argv[3:5]))
