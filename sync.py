
# Sync script: copy latest index.html + data from master, commit & push
import shutil, subprocess, os, sys
wd=os.path.dirname(os.path.abspath(__file__))
src='C:/Users/hardi/pot-and-plants/brand/website/'
shutil.copy(src+'index.html', wd+'/index.html')
shutil.copy(src+'products_data.json', wd+'/products_data.json')
for cmd in [['git','add','.'],['git','commit','-m','site update from pot-and-plants master'],['git','push','origin','main']]:
    r=subprocess.run(cmd,cwd=wd,capture_output=True,text=True)
    print(r.returncode, (r.stdout+r.stderr)[:200])
print('SYNC DONE')
