---
type: "Dataset"
title: "vivienda zona censal"
description: "vivienda zona censal"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "ine_idg"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_vivienda_zona_censal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_requerimiento_vivienda_zona_censal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_zona_censal/metadata.json"
    title: "Metadatos de requerimiento:vivienda zona censal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_zona_censal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vivienda zona censal"
    alt_label:
      - "requerimiento:vivienda zona censal"
      - "geodatosbolivia_ine_idg_requerimiento_vivienda_zona_censal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_requerimiento_vivienda_zona_censal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5025364
      sha256: "32a73872e1dbc3ae9451a7a5cd026d62d9d56c8008e54d81f7465ca150a643b0"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_requerimiento_vivienda_zona_censal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34699052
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_zona_censal/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_zona_censal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_zona_censal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.451142, -22.780452, -57.691165, -10.798909]
---

# vivienda zona censal

vivienda zona censal

## Ficha técnica

- **Capa original:** `requerimiento:vivienda zona censal`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_requerimiento_vivienda_zona_censal`](https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_vivienda_zona_censal)[^archive]
- **Fecha de archivado:** `2026-11-25`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4812
- **Extensión WGS84:** `[-69.451142, -22.780452, -57.691165, -10.798909]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_zona_censal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_requerimiento_vivienda_zona_censal) (`https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_vivienda_zona_censal`).
[^metadata]: Metadatos de requerimiento:vivienda zona censal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_zona_censal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_vivienda_zona_censal/datapackage.json`).
