---
type: "Attested Computation"
title: "Resumen de Omisiones de Normalización por Motivo y Fuente"
description: "Consulta DuckDB que agrupa las omisiones de normalización registradas según el clasificador de motivos."
runtime: "duckdb/1.5"
parameters:
  - name: "tipo_motivo"
    type: "string"
    description: "Filtro opcional de motivo ('crs', 'geometria', 'pmtiles' o '' para todos)."
tags:
  - "computation"
  - "duckdb"
  - "geodatos"
  - "TLP:CLEAR"
sources:
  - id: "cls-motivos"
    resource: "/classifications/motivos_omision_normalizacion.md"
    title: "Motivos de Omisión en Normalización"
  - id: "omitidos-csv"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/normalizar_omitidos.csv"
    title: "Registro de omisiones de normalización"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "computation"
  lineage:
    - relation: "prov:used"
      path: "/classifications/motivos_omision_normalizacion.md"
---

# Resumen de Omisiones de Normalización por Motivo y Fuente

Cruza `archivar/normalizar_omitidos.csv`[^omitidos-csv] con el clasificador [Motivos de Omisión en Normalización](../classifications/motivos_omision_normalizacion.md)[^cls-motivos] para diagnosticar cuellos de botella por geoservidor.

# Computation

```sql
SELECT
  o.geoserver,
  o.tipo AS codigo_motivo,
  m.label AS descripcion_motivo,
  COUNT(*) AS capas_omitidas,
  MAX(o.fecha) AS ultima_fecha
FROM read_csv_auto('archivar/normalizar_omitidos.csv') AS o
LEFT JOIN read_csv_auto('bundles/catalogo/classifications/motivos_omision_normalizacion.csv') AS m
  ON m.code = o.tipo
WHERE :tipo_motivo = '' OR o.tipo = :tipo_motivo
GROUP BY 1, 2, 3
ORDER BY capas_omitidas DESC, o.geoserver ASC;
```

[^cls-motivos]: Motivos de Omisión en Normalización (`/classifications/motivos_omision_normalizacion.md`).
[^omitidos-csv]: Registro de omisiones de normalización (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/normalizar_omitidos.csv`).
