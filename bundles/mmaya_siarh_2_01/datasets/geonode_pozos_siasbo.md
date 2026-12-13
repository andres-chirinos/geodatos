---
type: "Dataset"
title: "Pozos SIASBO"
description: "Ubicación de pozos registrados dentro de la base de datos de SIASBO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_siasbo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozos_siasbo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_siasbo/metadata.json"
    title: "Metadatos de geonode:pozos_siasbo_ en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos SIASBO"
    alt_label:
      - "geonode:pozos_siasbo_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pozos_siasbo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_siasbo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20566
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_siasbo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31468
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Pozos SIASBO

Ubicación de pozos registrados dentro de la base de datos de SIASBO

## Ficha técnica

- **Capa original:** `geonode:pozos_siasbo_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pozos_siasbo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_siasbo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 56

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozos_siasbo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_siasbo`).
[^metadata]: Metadatos de geonode:pozos_siasbo_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_siasbo/metadata.json`).
