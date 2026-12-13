---
type: "Dataset"
title: "f_24_25_aq1km_c"
description: "Capa vectorial geonode:f_24_25_aq1km_c de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_24_25_aq1km_c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_24_25_aq1km_c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_24_25_aq1km_c/metadata.json"
    title: "Metadatos de geonode:f_24_25_aq1km_c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_24_25_aq1km_c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "f_24_25_aq1km_c"
    alt_label:
      - "geonode:f_24_25_aq1km_c"
      - "geodatosbolivia_presidencia_geobolivia_geonode_f_24_25_aq1km_c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_24_25_aq1km_c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2024016
      sha256: "a614d71083a9db900802185fd5b0fc48d3dc7bbcfd6985be717dba00cc73ddae"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_24_25_aq1km_c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17158527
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_24_25_aq1km_c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_24_25_aq1km_c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_24_25_aq1km_c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.550839, -22.882827, -57.455, -9.750559]
---

# f_24_25_aq1km_c

Capa vectorial geonode:f_24_25_aq1km_c de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:f_24_25_aq1km_c`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_f_24_25_aq1km_c`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_24_25_aq1km_c)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24507
- **Extensión WGS84:** `[-69.550839, -22.882827, -57.455, -9.750559]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_24_25_aq1km_c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_24_25_aq1km_c) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_24_25_aq1km_c`).
[^metadata]: Metadatos de geonode:f_24_25_aq1km_c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_24_25_aq1km_c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_24_25_aq1km_c/datapackage.json`).
