import argparse
from pathlib import Path
import cv2
import pandas as pd
from src.utils.image_loader import list_images, load_image
from src.preprocessing.pipeline import PipelineConfig, process_image

def parse_args():
    parser = argparse.ArgumentParser(
        description="Nettoyage d'images de caractères Tifinagh manuscrits (sans interface graphique)."
    )
    parser.add_argument("--input", default="data/raw", help="Dossier des images originales.")
    parser.add_argument("--output", default="data/processed", help="Dossier des images nettoyées.")
    parser.add_argument("--rejected", default="data/rejected", help="Dossier des images non traitables.")
    parser.add_argument("--report", default="reports/quality_report.csv", help="Chemin du rapport CSV.")
    parser.add_argument("--size", type=int, default=128, help="Taille carrée de sortie.")
    parser.add_argument("--denoise", type=int, default=2, help="Force de débruitage (0-10).")
    parser.add_argument("--contrast", type=float, default=2.0, help="Limite CLAHE.")
    parser.add_argument("--threshold", choices=["otsu", "adaptive"], default="otsu")
    parser.add_argument("--padding", type=float, default=0.18, help="Marge relative (0-0.45).")
    parser.add_argument("--deskew", action="store_true", help="Active la correction légère d'inclinaison.")
    parser.add_argument("--invert", action="store_true", help="Caractère noir sur fond blanc.")
    return parser.parse_args()

def main():
    args = parse_args()
    input_dir, output_dir, rejected_dir = map(Path, [args.input, args.output, args.rejected])
    report_path = Path(args.report)
    output_dir.mkdir(parents=True, exist_ok=True)
    rejected_dir.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    images = list_images(input_dir) if input_dir.exists() else []
    if not images:
        print(f"Aucune image trouvée dans : {input_dir.resolve()}")
        print("Ajoutez des images PNG/JPG/BMP/TIFF dans data/raw puis relancez.")
        return

    config = PipelineConfig(
        size=args.size, denoise=args.denoise, contrast=args.contrast,
        threshold=args.threshold, padding=args.padding,
        deskew=args.deskew, invert=args.invert
    )
    rows = []
    print(f"{len(images)} image(s) trouvée(s). Début du traitement...\n")

    for index, path in enumerate(images, start=1):
        print(f"[{index}/{len(images)}] {path.name}")
        try:
            image = load_image(path)
            cleaned, metrics, _ = process_image(image, config)
            output_path = output_dir / f"{path.stem}_clean.png"
            success, encoded = cv2.imencode(".png", cleaned)
            if not success:
                raise ValueError("Échec de l'encodage PNG.")
            encoded.tofile(str(output_path))
            rows.append({"filename": path.name, **metrics, "output": str(output_path)})
            print(f"    OK -> {output_path}")
        except Exception as exc:
            rejected_path = rejected_dir / path.name
            try:
                rejected_path.write_bytes(path.read_bytes())
            except OSError:
                pass
            rows.append({"filename": path.name, "status": "REJETÉ",
                         "warnings": str(exc), "output": str(rejected_path)})
            print(f"    ERREUR -> {exc}")

    df = pd.DataFrame(rows)
    df.to_csv(report_path, index=False, encoding="utf-8-sig")
    success_count = sum(1 for row in rows if row.get("status") in ("OK", "À vérifier"))
    rejected_count = len(rows) - success_count
    print("\nTraitement terminé.")
    print(f"Images traitées : {success_count}")
    print(f"Images rejetées : {rejected_count}")
    print(f"Rapport CSV : {report_path.resolve()}")

if __name__ == "__main__":
    main()
