---
type: "Dataset"
title: "vivienda disperso 2024"
description: "vivienda disperso 2024"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "ine_idg"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_vivienda_disperso_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_requerimiento_vivienda_disperso_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_disperso_2024/metadata.json"
    title: "Metadatos de requerimiento:vivienda disperso 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_disperso_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vivienda disperso 2024"
    alt_label:
      - "requerimiento:vivienda disperso 2024"
      - "geodatosbolivia_ine_idg_requerimiento_vivienda_disperso_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_requerimiento_vivienda_disperso_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1988222
      sha256: "42dac7e73c54793a2589d36415140ce1f03a1741edcce2917a9d19300184ec49"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_requerimiento_vivienda_disperso_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90757471
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/ine_idg.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_disperso_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_disperso_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_disperso_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.845315, -57.682497, -9.790826]
---

# vivienda disperso 2024

vivienda disperso 2024

## Ficha técnica

- **Capa original:** `requerimiento:vivienda disperso 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_requerimiento_vivienda_disperso_2024`](https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_vivienda_disperso_2024)[^archive]
- **Fecha de archivado:** `2026-11-25`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21177
- **Extensión WGS84:** `[-69.604034, -22.845315, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_disperso_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_requerimiento_vivienda_disperso_2024) (`https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_vivienda_disperso_2024`).
[^metadata]: Metadatos de requerimiento:vivienda disperso 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_disperso_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_disperso_2024/datapackage.json`).
