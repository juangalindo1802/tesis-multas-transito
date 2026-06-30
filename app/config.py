from pathlib import Path

# Carpeta raíz del proyecto
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Carpeta donde están las salidas del cuaderno RE 3.3
RESULTS_DIR = PROJECT_ROOT / "results"

# Archivos de predicción futura
PRED_DIARIO_FILE = RESULTS_DIR / "re33_predicciones_diarias_futuras_febrero_2026.csv"
PRED_SEMANAL_FILE = RESULTS_DIR / "re33_predicciones_semanales_futuras_febrero_2026.csv"

# Archivos de ranking de zonas críticas
RANKING_DIARIO_FILE = RESULTS_DIR / "re33_ranking_zonas_criticas_diario_futuro_febrero_2026.csv"
RANKING_SEMANAL_FILE = RESULTS_DIR / "re33_ranking_zonas_criticas_semanal_futuro_febrero_2026.csv"

# Archivos para mapas
MAPA_DIARIO_FILE = RESULTS_DIR / "re33_mapa_predicciones_diarias_febrero_2026.csv"
MAPA_SEMANAL_FILE = RESULTS_DIR / "re33_mapa_predicciones_semanales_febrero_2026.csv"

# Configuración general
APP_TITLE = "Sistema Predictivo de Zonas con Alta Incidencia de Multas"
APP_SUBTITLE = "Resultados RE 4.1, RE 4.2 y RE 4.3"