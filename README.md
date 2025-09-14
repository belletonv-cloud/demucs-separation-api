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
