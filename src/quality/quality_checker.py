import numpy as np

def assess_quality(original, binary, bbox):
    """Contrôles simples; ces indicateurs ne remplacent pas une vérification visuelle."""
    h, w = original.shape[:2]
    x, y, bw, bh = bbox
    foreground_ratio = float(np.count_nonzero(binary)) / binary.size
    warnings = []
    if min(w, h) < 24:
        warnings.append("Résolution originale faible.")
    if foreground_ratio < 0.002:
        warnings.append("Très peu de pixels détectés comme caractère.")
    if foreground_ratio > 0.75:
        warnings.append("Image presque entièrement détectée comme premier plan.")
    if bw < 3 or bh < 3:
        warnings.append("Zone détectée anormalement petite.")
    return {
        "original_width": int(w),
        "original_height": int(h),
        "bbox_x": int(x),
        "bbox_y": int(y),
        "character_width": int(bw),
        "character_height": int(bh),
        "foreground_ratio": round(foreground_ratio, 6),
        "status": "À vérifier" if warnings else "OK",
        "warnings": " | ".join(warnings)
    }
