import json, shutil, subprocess, sys, tempfile
from pathlib import Path
root=Path(sys.argv[1]).resolve()
(root/'build/tests').mkdir(parents=True,exist_ok=True)
work=Path(tempfile.mkdtemp(prefix='smoke-',dir=root/'build/tests'))
source=work/'中文 sample.txt'
source.write_text('zebra\n<p>斑马 / ˈzebrə</p>\n</>\napple\n<div>first\nsecond</div>\n</>\napple\n<p>duplicate</p>\n</>\nlink\n@@@LINK=apple\n</>\n',encoding='utf-8',newline='\n')
resources=work/'资源 files'
(resources/'nested').mkdir(parents=True)
(resources/'nested'/'中文.css').write_text('body { color: red; }',encoding='utf-8')
(resources/'audio.bin').write_bytes(bytes(range(256)))
def run(action,*args,ok=True):
    command=[sys.executable,str(root/'run.py'),f'--{action}','--file',str(args[0]),'--output',str(args[1])]
    result=subprocess.run(command,capture_output=True,text=True,encoding='utf-8',errors='replace')
    if (result.returncode==0)!=ok:
        print(result.stdout,result.stderr)
        raise RuntimeError(command)
    return result.stdout[-1200:]
results={}
for suffix,src in [('mdx',source),('mdd',resources)]:
    archive=work/f'test.{suffix}'
    results[suffix]=run('pack',src,archive)
    run('verify',src,archive)
    run('unpack',archive,work/f'unpacked-{suffix}')
    run('pack',src,archive,ok=False)
    run('unpack',archive,work/f'unpacked-{suffix}',ok=False)
source.write_text(source.read_text(encoding='utf-8').replace('first','CHANGED'),encoding='utf-8')
run('verify',source,work/'test.mdx',ok=False)
shutil.rmtree(work)
print(json.dumps({'passed':True,'checks':['MDX Unicode, duplicate keys, multiline HTML, link','MDD nested Unicode paths and binary bytes','existing output rejected','changed content rejected'], 'results':results},ensure_ascii=False,indent=2))
