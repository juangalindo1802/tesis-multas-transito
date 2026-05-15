from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent

RESULTS_DIR = PROJECT_DIR / "results"

ARCHIVO_DIARIO = RESULTS_DIR / "re33_predicciones_diarias_futuras_febrero_2026.csv"
ARCHIVO_SEMANAL = RESULTS_DIR / "re33_predicciones_semanales_futuras_febrero_2026.csv"

ARCHIVO_RANKING_DIARIO = RESULTS_DIR / "re33_ranking_zonas_criticas_diario_futuro_febrero_2026.csv"
ARCHIVO_RANKING_SEMANAL = RESULTS_DIR / "re33_ranking_zonas_criticas_semanal_futuro_febrero_2026.csv"

ARCHIVO_MAPA_DIARIO = RESULTS_DIR / "re33_mapa_predicciones_diarias_febrero_2026.csv"
ARCHIVO_MAPA_SEMANAL = RESULTS_DIR / "re33_mapa_predicciones_semanales_febrero_2026.csv"

PAGE_TITLE = "Sistema Predictivo de Multas de Tránsito"
PAGE_ICON = "🚦"