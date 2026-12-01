#!/usr/bin/env python3
"""Retire un point de data.js (demande de retrait d'une personne, doublon, erreur).

Usage (étape 1, simple vérification) :
    python3 06_retirer_point.py --annee 1923 --id 482
Usage (étape 2, retrait effectif) :
    python3 06_retirer_point.py --annee 1923 --id 482 --confirmer --motif "demande de retrait du ..."

Sans --confirmer, le script montre seulement le point trouvé et ne modifie rien.
Avec --confirmer : copie de sécurité data.js.sauvegarde, retrait du point, ligne ajoutée à retraits.log
(date, année, id_obs, motif ; le nom n'est PAS recopié dans le journal).
Le point retiré doit aussi être retiré de la base Catima par l'équipe, et le nouveau data.js déposé sur GitHub.
"""
import argparse, shutil, datetime
from carte_lib import *

ap = argparse.ArgumentParser()
ap.add_argument('--annee', type=int, required=True); ap.add_argument('--id', required=True)
ap.add_argument('--data'); ap.add_argument('--confirmer', action='store_true'); ap.add_argument('--motif', default='')
a = ap.parse_args()
chemin = trouver_data_js(a.data); cfg = charger(chemin)
liste = cfg['PTS'].get(str(a.annee), [])
trouves = [d for d in liste if str(d['id_obs']) == str(a.id)]
if not trouves:
    raise SystemExit(f"Aucun point avec id_obs={a.id} en {a.annee}.")
for d in trouves:
    print(f"Trouvé : {d['nom']} | {a.annee} | fortune {d['fortune']} | {d['adr_hist']} | {d['url']}")
if not a.confirmer:
    raise SystemExit("Rien n'a été modifié. Ajouter --confirmer pour retirer ce point.")
shutil.copy(chemin, chemin + '.sauvegarde')
cfg['PTS'][str(a.annee)] = [d for d in liste if str(d['id_obs']) != str(a.id)]
sauver(cfg, chemin)
with open('retraits.log', 'a', encoding='utf-8') as f:
    f.write(f"{datetime.date.today()};{a.annee};{a.id};{a.motif}\n")
print(f"Point retiré. Ancienne version : {chemin}.sauvegarde ; journal : retraits.log")
