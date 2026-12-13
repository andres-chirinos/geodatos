---
type: "Dataset"
title: "Subestaciones_SIN_May_2021"
description: "Capa vectorial geonode:Subestaciones_SIN_May_2021 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_may_2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_may_2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_may_2021/metadata.json"
    title: "Metadatos de geonode:Subestaciones_SIN_May_2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_may_2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones_SIN_May_2021"
    alt_label:
      - "geonode:Subestaciones_SIN_May_2021"
      - "geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_may_2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_may_2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14605
      sha256: "47283b7bed60934e87404c994ea472d68b28337741b9e89ea497aa4cc08cd3c4"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_may_2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56507
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_may_2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28452
      sha256: "f0323fc3cf068bab1c2eebf0552c51226e7cb5c0f6bfde40e262d45a0a5f195b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_may_2021/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_may_2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_may_2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.519399, -13.747522]
---

# Subestaciones_SIN_May_2021

Capa vectorial geonode:Subestaciones_SIN_May_2021 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Subestaciones_SIN_May_2021`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_may_2021`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_may_2021)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 214
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.519399, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_may_2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_may_2021) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_may_2021`).
[^metadata]: Metadatos de geonode:Subestaciones_SIN_May_2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_may_2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_may_2021/datapackage.json`).
