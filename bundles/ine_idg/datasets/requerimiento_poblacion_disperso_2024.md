---
type: "Dataset"
title: "poblacion disperso 2024"
description: "poblacion disperso 2024"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "ine_idg"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_poblacion_disperso_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_requerimiento_poblacion_disperso_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_poblacion_disperso_2024/metadata.json"
    title: "Metadatos de requerimiento:poblacion disperso 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_poblacion_disperso_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "poblacion disperso 2024"
    alt_label:
      - "requerimiento:poblacion disperso 2024"
      - "geodatosbolivia_ine_idg_requerimiento_poblacion_disperso_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_requerimiento_poblacion_disperso_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2063878
      sha256: "9fe1c401e234719b79713c51f1446a7e01dd7ee3702ba9af1e4be61184cee695"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_requerimiento_poblacion_disperso_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 162362197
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_poblacion_disperso_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_poblacion_disperso_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_poblacion_disperso_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.845315, -57.682497, -9.790826]
---

# poblacion disperso 2024

poblacion disperso 2024

## Ficha técnica

- **Capa original:** `requerimiento:poblacion disperso 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_requerimiento_poblacion_disperso_2024`](https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_poblacion_disperso_2024)[^archive]
- **Fecha de archivado:** `2026-11-25`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20868
- **Extensión WGS84:** `[-69.604034, -22.845315, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_poblacion_disperso_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_requerimiento_poblacion_disperso_2024) (`https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_poblacion_disperso_2024`).
[^metadata]: Metadatos de requerimiento:poblacion disperso 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_poblacion_disperso_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_poblacion_disperso_2024/datapackage.json`).
