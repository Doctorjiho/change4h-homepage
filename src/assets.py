# 글꼴 줄이기 + 공유 이미지 만들기
import subprocess, pathlib, re
S='/tmp/claude-0/s/452986043317/scratchpad'; H=pathlib.Path(__file__).parent; (H/'fonts').mkdir(exist_ok=True)
t=''.join((H/f).read_text() for f in ('content.py','posts.py','build.py','app.js','config.js'))
chars=''.join(sorted(set(t)|set(map(chr,range(32,127)))))
# 나중에 글을 고쳐도 글자가 깨지지 않도록 자주 쓰는 한글 2350자를 함께 넣음
ks=''.join(bytes([a,b]).decode('euc-kr') for a in range(0xB0,0xC9) for b in range(0xA1,0xFF))
(pathlib.Path(S)/'chars.txt').write_text(chars+ks+'·–—…‘’“”『』《》‹›×→')
run=lambda *a: subprocess.run(a,check=True)
run('fonttools','varLib.instancer',S+'/fonts/serif.ttf','wght=600','-o',S+'/serif600.ttf','-q')
for src,dst in((S+'/serif600.ttf','serif'),(S+'/npm/pretendard-1.3.9/package/dist/public/variable/PretendardVariable.ttf','sans')):
    run('pyftsubset',src,'--text-file='+S+'/chars.txt','--flavor=woff2','--layout-features=kern,liga,calt,ccmp,locl,mark','--output-file='+str(H/'fonts'/(dst+'.woff2')))
