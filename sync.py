# Sync script: copy latest index.html + data + images from master, commit & push
import shutil, subprocess, os, glob
wd=os.path.dirname(os.path.abspath(__file__))
src='C:/Users/hardi/pot-and-plants/brand/website/'
shutil.copy(src+'index.html', wd+'/index.html')
shutil.copy(src+'products_data.json', wd+'/products_data.json')
imgd=os.path.join(wd,'img'); os.makedirs(imgd,exist_ok=True)
for p in glob.glob(src+'img/p*.jpg'):
    shutil.copy(p, imgd)
for cmd in [['git','add','.'],['git','commit','-m','site update: images + data from master'],['git','push','origin','main']]:
    r=subprocess.run(cmd,cwd=wd,capture_output=True,text=True)
    print(r.returncode, (r.stdout+r.stderr)[:300])
print('SYNC DONE')
