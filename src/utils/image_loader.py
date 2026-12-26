from pathlib import Path
import cv2
import numpy as np

SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}

def list_images(folder: Path):
    """Retourne les fichiers image pris en charge, triés par nom."""
    folder = Path(folder)
    return sorted(p for p in folder.iterdir()
                  if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS)

def load_image(path: Path) -> np.ndarray:
    """Lit une image, y compris les chemins Windows contenant des caractères spéciaux."""
    path = Path(path)
    data = np.fromfile(str(path), dtype=np.uint8)
    image = cv2.imdecode(data, cv2.IMREAD_UNCHANGED)
    if image is None or image.size == 0:
        raise ValueError(f"Image illisible : {path.name}")
    if image.ndim == 3 and image.shape[2] == 4:
        # Composite alpha onto white to avoid unexpected dark transparent backgrounds.
        bgr = cv2.cvtColor(image, cv2.COLOR_BGRA2BGR)
        alpha = cv2.cvtColor(image, cv2.COLOR_BGRA2GRAY)
        white = np.full_like(bgr, 255)
        mask = (alpha > 0).astype(np.uint8)[:, :, None]
        image = np.where(mask == 1, bgr, white)
    return image
