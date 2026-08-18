import pandas as pd
import json
from pathlib import Path

ruta = Path("/content/drive/MyDrive/Proyecto_semana_3")
raw_path = ruta / "data" / "raw"

# 1. Creación de matriculas.csv
pd.DataFrame({
    "cod_prov": ["01", "09", "17", "11"],
    "estudiantes_matriculados": [45000, 120000, 135000, 22000],
    "universidades_activas": [4, 8, 9, 2]
}).to_csv(raw_path / "matriculas.csv", index=False)

# 2. Creación de becas.xlsx (con 4 filas de basura al inicio)
with pd.ExcelWriter(raw_path / "becas.xlsx", engine="openpyxl") as w:
    pd.DataFrame([["SECRETARÍA DE EDUCACIÓN"], ["DIRECCIÓN DE BECAS"], ["PERIODO 2026-01"], ["DOCUMENTO BORRADOR"]]).to_excel(w, header=False, index=False)
    pd.DataFrame({
        "prov_id": ["01", "09", "17", "11"],
        "becas_solicitadas": [3100, 9500, 11000, 1800],
        "becas_otorgadas": [1200, 3800, 5200, 900]
    }).to_excel(w, startrow=4, index=False)

# 3. Creación de vulnerabilidad.json
json_vuln = [
    {"codigo_inec": "01", "info_social": {"indice_vulnerabilidad": 0.28, "zona_prioritaria": "No"}},
    {"codigo_inec": "09", "info_social": {"indice_vulnerabilidad": 0.54, "zona_prioritaria": "Sí"}},
    {"codigo_inec": "17", "info_social": {"indice_vulnerabilidad": 0.31, "zona_prioritaria": "No"}},
    {"codigo_inec": "11", "info_social": {"indice_vulnerabilidad": 0.62, "zona_prioritaria": "Sí"}}
]
with open(raw_path / "vulnerabilidad.json", "w", encoding="utf-8") as f:
    json.dump(json_vuln, f)

# 4. Catálogo oficial
pd.DataFrame({
    "cod_provincia": ["01", "09", "17", "11", "20"], # Galápagos (20) no tiene registros este mes
    "provincia": ["Azuay", "Guayas", "Pichincha", "Loja", "Galápagos"]
}).to_csv(raw_path / "catalogo_provincias.csv", index=False)

print(" Datos de prueba generados...")