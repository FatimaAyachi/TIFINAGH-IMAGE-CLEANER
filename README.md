# TIFINAGH IMAGE CLEANER — CLI

Programme Python sans interface graphique pour le prétraitement d'images de caractères Tifinagh manuscrits (une image par fichier).

## 1. Installation (Windows PowerShell)

```powershell
cd TIFINAGH-IMAGE-CLEANER-CLI
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 2. Ajouter les images

Placer les images originales dans `data/raw/`. Formats acceptés : PNG, JPG, JPEG, BMP, TIFF.

## 3. Exécuter toutes les étapes

```powershell
python main.py
```

Par défaut, les images nettoyées sont enregistrées dans `data/processed/`, les images non traitables dans `data/rejected/`, et le rapport dans `reports/quality_report.csv`.

## 4. Options

```powershell
python main.py --input data/raw --output data/processed --rejected data/rejected --report reports/quality_report.csv --size 128
```

Autres paramètres :

```powershell
python main.py --help
```

- `--threshold otsu` ou `--threshold adaptive`
- `--denoise 0` à `10` (commencer par 2; trop fort peut supprimer des traits fins)
- `--contrast 2.0`
- `--padding 0.18`
- `--deskew` active la correction légère de l'inclinaison (désactivée par défaut)
- `--invert` produit un caractère noir sur fond blanc (par défaut : caractère blanc sur fond noir)

## 5. Exécuter une étape séparément

Chaque opération est dans son propre module sous `src/preprocessing/`. Exemple :

```powershell
python -c "from pathlib import Path; from src.utils.image_loader import load_image; from src.preprocessing.grayscale import to_grayscale; import cv2; img=load_image(Path('data/raw/exemple.png')); cv2.imwrite('grayscale.png', to_grayscale(img))"
```

Les modules peuvent être importés séparément depuis un autre script Python. Voir les docstrings des modules.

## 6. Étapes du pipeline

1. Chargement de l'image
2. Conversion en niveaux de gris
3. Réduction prudente du bruit
4. Amélioration du contraste
5. Binarisation
6. Correction facultative de l'inclinaison
7. Détection et recadrage du caractère
8. Redimensionnement et centrage sur une toile carrée
9. Contrôle qualité et rapport CSV

## Important
- Le programme ne fait ni classification, ni OCR, ni apprentissage automatique.
- Les originaux ne sont jamais modifiés.
- Les images signalées doivent être vérifiées visuellement.
- Les caractères Tifinagh peuvent comporter des points ou traits séparés : le nettoyage des petites composantes est volontairement désactivé pour ne pas supprimer des détails significatifs.
- La binarisation Otsu est un point de départ. Vérifier les images lorsque l'éclairage ou le fond varie.
