# Usage : python3 generer_mois.py AAAA MM [dossier_sortie]
# Génère cartes/AAAA-MM-JJ.png et legendes/AAAA-MM-JJ.txt pour chaque jour du mois.
import sys,calendar,subprocess,os,shutil
y,m=int(sys.argv[1]),int(sys.argv[2]);out=sys.argv[3] if len(sys.argv)>3 else '.'
os.makedirs(out+'/cartes',exist_ok=True);os.makedirs(out+'/legendes',exist_ok=True)
here=os.path.dirname(os.path.abspath(__file__))
for d in range(1,calendar.monthrange(y,m)[1]+1):
    k=f'{y}-{m:02d}-{d:02d}';png=f'{out}/cartes/{k}.png'
    subprocess.run(['python3',here+'/carte_du_jour.py',k,png],check=True,stdout=subprocess.DEVNULL)
    shutil.move(png+'.txt',f'{out}/legendes/{k}.txt')
print('ok',y,m)
