import sys,subprocess,pocketsphinx
d=pocketsphinx.Decoder()
raw=subprocess.check_output(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-t','1022','-ar','16000','-ac','1','-f','s16le','-'])
for t in range(0,1020,24):
 d.start_utt();d.process_raw(raw[t*32000:(t+24)*32000],False,True);d.end_utt()
 print(' '.join(f'{t+s.start_frame/100:.2f} {s.word}' for s in d.seg() if s.word[0]!='<'),flush=True)
