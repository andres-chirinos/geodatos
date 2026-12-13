---
type: "Dataset"
title: "lim_pro_bol"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_bol"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_bol)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_bol/metadata.json"
    title: "Metadatos de geonode:lim_pro_bol en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_bol/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lim_pro_bol"
    alt_label:
      - "geonode:lim_pro_bol"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_bol"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_bol/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1622570
      sha256: "d2914b3e55de6d1d58757e7ea84ae1799e8ddf3bdce5881dddc7e2b2686adb17"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_bol/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3593279
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_bol/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_bol/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_bol/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -20.961256, -65.753342, -13.950757]
---

# lim_pro_bol

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:lim_pro_bol`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_bol`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_bol)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-69.644931, -20.961256, -65.753342, -13.950757]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_bol/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_bol) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_bol`).
[^metadata]: Metadatos de geonode:lim_pro_bol en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_bol/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_bol/datapackage.json`).
