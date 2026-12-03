#!/usr/bin/env python3
"""Carte du jour Tsarahonenana : python3 carte_du_jour.py [AAAA-MM-JJ] [sortie.png]
Affiche le message du jour (même règle que le Cockpit de Ravinala) sur un paysage de ravinala. Sortie : PNG 1200x1200 + légende dans <sortie>.txt"""
import sys,datetime,subprocess,textwrap,html,os
M=["Construire des foyers, éduquer des esprits, transformer des vies.","Un toit solide, c'est d'abord une famille qui dort en paix.","Chaque enfant à l'école est une promesse tenue à toute une communauté.","Protéger un enfant, c'est protéger l'avenir d'un village.","La confiance se construit comme une maison : brique après brique, preuve après preuve.","Un retour d'information entendu, c'est une communauté respectée.","Après le cyclone, l'entraide reconstruit plus vite que n'importe quel outil.","Rendre des comptes, c'est honorer la confiance de ceux que nous servons.","Ce qui se construit ensemble tient plus longtemps.","Une plainte écoutée avec respect devient une occasion de s'améliorer.","Dans chaque communauté que nous servons, la dignité n'attend pas.","Éduquer, c'est semer aujourd'hui l'ombre dont les enfants profiteront demain.","Aucune distribution n'est terminée tant que chaque famille n'a pas été entendue.","L'intégrité ne se décrète pas : elle se pratique chaque jour, dans chaque achat, chaque mission.","Un abri d'urgence est le premier pas vers un foyer durable.","Les communautés connaissent leurs besoins : notre rôle est d'abord d'écouter.","Chaque signalement protège quelqu'un : parler est un acte de courage, écouter est un devoir.","Transformer des vies commence par respecter celles que l'on accompagne.","Ensemble, les petits gestes bâtissent les grands changements.","Un projet réussi se mesure au sourire des familles, pas seulement aux chiffres.","La transparence est la meilleure des fondations.","Une école bien construite, c'est un quartier qui lève la tête.","Là où l'abri, l'eau et l'école se rejoignent, la vie reprend sa place.","Merci aux équipes de terrain qui marchent jusqu'aux hameaux les plus lointains.","Soutenir un foyer, c'est soutenir la fierté de toute une famille.","L'urgence ne justifie jamais de négliger la dignité.","Former un jeune aujourd'hui, c'est équiper une communauté pour demain.","Un partenaire de confiance se reconnaît à sa parole tenue.","Mieux préparés, mieux protégés : la préparation aux crises sauve des vies.","Gardons les yeux sur l'essentiel : les familles que nous servons.","« Izay mitambatra vato, izay misaraka fasika. » Ohabolana malagasy : unis, nous sommes pierre ; divisés, nous sommes sable.","« Aleo very tsikalakalam-bola, toy izay very tsikalakalam-pihavanana. » Ohabolana : mieux vaut perdre de l'argent que perdre l'amitié et la bonne entente.","Chaque jour est une occasion de construire quelque chose qui dure."]
Q=[("Seul, on va plus vite ; ensemble, on va plus loin.","Proverbe africain"),("Je suis parce que nous sommes.","Philosophie ubuntu, Afrique australe"),("Un voyage de mille lieues commence par un premier pas.","Lao-tseu"),("Il faut tout un village pour élever un enfant.","Proverbe africain"),("Un enfant, un enseignant, un livre et un stylo peuvent changer le monde.","Malala Yousafzai, ONU, 2013"),("Apprendre sans réfléchir est vain ; réfléchir sans apprendre est dangereux.","Confucius"),("Mieux vaut allumer une bougie que maudire l'obscurité.","Proverbe chinois"),("Rien pour nous, sans nous.","Devise du mouvement des personnes handicapées"),("Ce n'est pas parce que les choses sont difficiles que nous n'osons pas ; c'est parce que nous n'osons pas qu'elles sont difficiles.","Sénèque"),("Connais-toi toi-même.","Inscription du temple de Delphes"),("Les droits humains commencent près de chez soi.","Eleanor Roosevelt, 1958"),("Prévenir et alléger les souffrances humaines partout où elles se trouvent.","Principe d'humanité, Croix-Rouge et Croissant-Rouge"),("L'éducation est l'arme la plus puissante pour changer le monde.","Nelson Mandela"),("L'espoir est un rêve fait en étant éveillé.","Attribué à Aristote"),("Le courage n'est pas l'absence de peur, mais la capacité de la vaincre.","Nelson Mandela"),("La pauvreté n'est pas naturelle : elle est faite par les hommes et peut être vaincue par eux.","Nelson Mandela"),("Quand les toiles d'araignée s'unissent, elles peuvent arrêter un lion.","Proverbe éthiopien"),("Ne fais pas aux autres ce que tu ne voudrais pas qu'on te fasse.","Confucius"),("Celui qui déplace une montagne commence par enlever de petites pierres.","Proverbe chinois"),("On ne peut rien enseigner à autrui ; on peut seulement l'aider à découvrir.","Attribué à Galilée"),("L'avenir appartient à ceux qui croient à la beauté de leurs rêves.","Attribué à Eleanor Roosevelt"),("Les grandes choses naissent d'une succession de petites choses réunies.","Vincent Van Gogh"),("La bonté est un langage que le sourd peut entendre et l'aveugle voir.","Attribué à Mark Twain"),("Ce n'est pas la montagne que nous conquérons, mais nous-mêmes.","Edmund Hillary"),("Je suis un homme : rien d'humain ne m'est étranger.","Térence"),("Celui qui a un pourquoi peut supporter presque n'importe quel comment.","Friedrich Nietzsche"),("Une seule main ne peut attacher un fagot.","Proverbe africain"),("Le monde a assez pour les besoins de chacun, pas pour l'avidité de tous.","Attribué à Gandhi"),("Toute l'obscurité du monde ne peut éteindre la lumière d'une seule bougie.","Attribué à saint François d'Assise"),("Le meilleur moment pour planter un arbre était il y a vingt ans ; le deuxième est maintenant.","Proverbe populaire")]
d=datetime.date.fromisoformat(sys.argv[1]) if len(sys.argv)>1 else (datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).date())
out=sys.argv[2] if len(sys.argv)>2 else 'carte_du_jour.png'
n=(d-datetime.date(2026,1,1)).days;msg=M[n%len(M)];auth=None;label='MESSAGE DU JOUR'
if d>=datetime.date(2026,12,4) and d.day%2==0:
    msg,auth=Q[((d-datetime.date(2026,12,4)).days//2)%len(Q)];label='CITATION DU JOUR'
PAL=[('#fff1cf','#ffc98a','#f48a3c'),('#ffe3c2','#ff9d5c','#e8552a'),('#e6f3d6','#ffd9a0','#f7a04a'),('#ffe9d6','#f6b184','#d9553a'),('#f3efd2','#ffcf8c','#f08a3a')]
sky=PAL[n%len(PAL)]
size=62 if len(msg)<75 else 54 if len(msg)<110 else 46 if len(msg)<150 else 40
lines=textwrap.wrap(msg,width=int(820/(size*0.64)))
lh=int(size*1.3);H=len(lines)*lh;y0=430-H//2+size*0.8
if auth: y0-=45
ay=int(y0+(len(lines)-1)*lh+55)
at=(f'<text x="600" y="{ay}" text-anchor="middle" font-family="DejaVu Serif,serif" font-style="italic" font-size="28" fill="#8a4a1c">— {html.escape(auth)}</text>' if auth else '')
txt=''.join(f'<text x="600" y="{y0+i*lh}" text-anchor="middle" font-family="DejaVu Serif,Liberation Serif,serif" font-weight="bold" font-size="{size}" fill="#1d3a22">{html.escape(l)}</text>' for i,l in enumerate(lines))
leaves=''
for i in range(11):
    a=-72+14.4*i
    leaves+=f'<g transform="translate(600 1010) rotate({a:.1f}) scale(1.3)"><path d="M-2.4 0 L-1.4 -72 L1.4 -72 L2.4 0Z" fill="#6f8f2a"/><path d="M0 -66 C-17 -84 -21 -138 -11 -172 C-7 -184 -3 -190 0 -196 C3 -190 7 -184 11 -172 C21 -138 17 -84 0 -66Z" fill="url(#lf)" stroke="#173f1f" stroke-width="1.6"/><path d="M0 -70 L0 -192" stroke="#e8f3c8" stroke-width="1.8"/></g>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset=".55" stop-color="{sky[1]}"/><stop offset="1" stop-color="{sky[2]}"/></linearGradient>
<linearGradient id="lf" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#1f7a33"/><stop offset="1" stop-color="#6fb843"/></linearGradient>
<linearGradient id="tr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6e4520"/><stop offset=".5" stop-color="#9a6a37"/><stop offset="1" stop-color="#6e4520"/></linearGradient></defs>
<rect width="1200" height="1200" fill="url(#sky)"/>
<circle cx="600" cy="880" r="210" fill="#fd560e" opacity=".9"/>
<path d="M0 1010 Q260 900 560 970 Q860 890 1200 990 L1200 1200 L0 1200Z" fill="#2f8a3d"/>
<path d="M0 1080 Q330 1010 640 1060 Q930 1010 1200 1070 L1200 1200 L0 1200Z" fill="#1f6a2e"/>
<path d="M575 1010 L568 1130 L632 1130 L625 1010Z" fill="url(#tr)" opacity=".0"/>
<rect x="120" y="80" width="960" height="620" rx="36" fill="#fffaf0" opacity=".9"/>
<text x="600" y="165" text-anchor="middle" font-family="DejaVu Sans,sans-serif" font-weight="bold" font-size="30" letter-spacing="6" fill="#d8420c">{label}</text>
<path d="M520 192 L680 192" stroke="#2f8a3d" stroke-width="5" stroke-linecap="round"/>
{txt}{at}
<text x="600" y="655" text-anchor="middle" font-family="DejaVu Sans,sans-serif" font-size="26" fill="#4a5a4c">TsaraBase e-learning by Tsarahonenana Madagascar</text>
<g opacity=".95">{leaves}</g>
<rect x="580" y="1000" width="40" height="150" fill="url(#tr)"/>
<text x="600" y="1175" text-anchor="middle" font-family="DejaVu Sans,sans-serif" font-size="24" fill="#e9f6e3">{d.strftime("%d/%m/%Y")}</text>
</svg>'''
open(out+'.svg','w').write(svg)
subprocess.run(['rsvg-convert','-w','1200','-h','1200',out+'.svg','-o',out],check=True)
os.remove(out+'.svg')
open(out+'.txt','w').write(msg+((" — "+auth+" (traduction libre)") if auth else "")+"\n\nTsaraBase e-learning by Tsarahonenana Madagascar\n#Tsarahonenana #Madagascar\n")
print(msg)
