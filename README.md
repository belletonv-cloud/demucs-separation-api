# Demucs Separation API

API web simple pour séparer les pistes d’un morceau à partir d’une URL YouTube, basée sur Demucs et Flask.

## Fonctionnalités
- Télécharge l’audio d’une vidéo YouTube (yt-dlp)
- Sépare les pistes (batterie, basse, voix, autres) avec Demucs
- Retourne un ZIP des pistes séparées

## Utilisation locale

```bash
pip install -r requirements.txt
python demucs_api.py
```

POST sur `/separate` avec un JSON :
```json
{"url": "https://www.youtube.com/watch?v=..."}
```

## Déploiement Render
1. Mets ce dossier sur GitHub
2. Sur https://render.com/ :
   - New Web Service
   - Python 3, build: `pip install -r requirements.txt`, start: `python demucs_api.py`
3. Lance le service et récupère l’URL publique

## Limites
- Render ne propose pas de GPU gratuit (séparation lente)
- Pour usage intensif, préférer un VPS ou cloud avec GPU

---

Projet open source, libre d’utilisation.

## Pipeline partitions batterie audio-réalistes (Godot)

Ce dépôt contient un workflow complet pour générer automatiquement une partition de batterie à partir d’un fichier audio, utilisable dans le Godot Drum Trainer.

Résumé du flux:
- Séparer voix/instrumental avec Demucs
- Extraire la piste drums de l’instrumental avec Demucs
- Découper la batterie en éléments (kick, snare, hi-hat, ride, crash, etc.) avec AudioSep
- Générer une partition « tracks » (événements + vélocités) via `gen_partition_from_stems.py`
- Aplatir en `partition.json` au format Godot via `flatten_partition_tracks.py`

Fichier d’orchestration: `full_auto_workflow.py`
- Entrée: `comment_ne_pas_te_louer.wav` (modifiable en haut du fichier)
- Sorties: sous `resultats_workflow_auto/` et un `partition.json` Godot à la racine du projet

Notes:
- Ajuste `AUDIOSEP_CONFIG` et `AUDIOSEP_CKPT` si besoin (chemins AudioSep)
- Le seuil `--velocity-threshold 0.05` filtre les coups très faibles; augmente-le si trop de faux positifs
- Mapping couleurs/pads dans Godot: snare=rouge, hi-hat=jaune, ride=bleu, crash=vert, kick=orange
