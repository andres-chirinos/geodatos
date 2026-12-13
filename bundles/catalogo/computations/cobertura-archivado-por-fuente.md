---
type: "Attested Computation"
title: "Cobertura de Archivado y Normalización por Geoservidor"
description: "Consulta DuckDB que calcula capas descubiertas, paquetes archivados y tasa de normalización GeoParquet por geoservidor."
runtime: "duckdb/1.5"
parameters:
  - name: "min_paquetes"
    type: "integer"
    description: "Mínimo de paquetes archivados para incluir un geoservidor en el reporte."
tags:
  - "computation"
  - "duckdb"
  - "geodatos"
  - "TLP:CLEAR"
sources:
  - id: "ds-capas"
    resource: "/datasets/capas-descubiertas.md"
    title: "Capas Descubiertas en Geoservidores"
  - id: "ds-paquetes"
    resource: "/datasets/paquetes-archivados.md"
    title: "Paquetes Vectoriales Archivados en Archive.org"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "computation"
  lineage:
    - relation: "prov:used"
      path: "/datasets/capas-descubiertas.md"
    - relation: "prov:used"
      path: "/datasets/paquetes-archivados.md"
---

# Cobertura de Archivado y Normalización por Geoservidor

Combina [Capas Descubiertas](../datasets/capas-descubiertas.md)[^ds-capas] con [Paquetes Vectoriales Archivados](../datasets/paquetes-archivados.md)[^ds-paquetes] para medir la cobertura de preservación y normalización por proveedor.

# Computation

```sql
WITH descubiertas AS (
  SELECT geoserver, COUNT(*) AS capas_descubiertas
  FROM read_csv_auto('descubrir/capas.csv')
  GROUP BY geoserver
),
archivadas AS (
  SELECT
    geoserver,
    COUNT(*) AS paquetes_archivados,
    SUM(CASE WHEN lower(CAST(normalizado AS VARCHAR)) = 'true' THEN 1 ELSE 0 END) AS paquetes_normalizados,
    SUM(CASE WHEN bytes_pmtiles IS NOT NULL AND CAST(bytes_pmtiles AS BIGINT) > 0 THEN 1 ELSE 0 END) AS paquetes_pmtiles
  FROM read_csv_auto('archivar/paquetes.csv')
  GROUP BY geoserver
)
SELECT
  a.geoserver,
  COALESCE(d.capas_descubiertas, 0) AS capas_descubiertas,
  a.paquetes_archivados,
  a.paquetes_normalizados,
  a.paquetes_pmtiles,
  ROUND(100.0 * a.paquetes_normalizados / NULLIF(a.paquetes_archivados, 0), 2) AS pct_normalizado
FROM archivadas AS a
LEFT JOIN descubiertas AS d ON d.geoserver = a.geoserver
WHERE a.paquetes_archivados >= :min_paquetes
ORDER BY a.paquetes_archivados DESC, a.geoserver ASC;
```

[^ds-capas]: Capas Descubiertas en Geoservidores (`/datasets/capas-descubiertas.md`).
[^ds-paquetes]: Paquetes Vectoriales Archivados en Archive.org (`/datasets/paquetes-archivados.md`).
