from typing import Any
import pandas as pd
import json

def leer_csv(ruta, sep=",", encoding="utf-8", dtype=None, dates=None):
  return pd.read_csv(ruta, sep=sep, encoding=encoding, dtype=dtype, parse_dates=dates)

def leer_excel(ruta, sheet, skiprows, dtype, dates):
  return pd.read_excel(ruta, sheet_name=sheet, skiprows=skiprows, dtype=dtype, parse_dates=dates)

def leer_json(ruta):
  with open(ruta, "r", encoding="utf-8") as f:
    raw_json = json.load(f)
  return pd.json_normalize(raw_json)
  