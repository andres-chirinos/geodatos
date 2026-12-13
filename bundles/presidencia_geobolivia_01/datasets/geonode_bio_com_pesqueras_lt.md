---
type: "Dataset"
title: "bio_com_pesqueras_lt"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_com_pesqueras_lt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bio_com_pesqueras_lt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_com_pesqueras_lt/metadata.json"
    title: "Metadatos de geonode:bio_com_pesqueras_lt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_com_pesqueras_lt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bio_com_pesqueras_lt"
    alt_label:
      - "geonode:bio_com_pesqueras_lt"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bio_com_pesqueras_lt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bio_com_pesqueras_lt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19114
      sha256: "5d2732aa7ed7cafa50c2088ba7dafc5e7da705c9aaadfc3c42b2f5f4b9612d64"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bio_com_pesqueras_lt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 70523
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_com_pesqueras_lt/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_com_pesqueras_lt/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_com_pesqueras_lt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.806255, -16.59505, -68.569731, -15.130086]
---

# bio_com_pesqueras_lt

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:bio_com_pesqueras_lt`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bio_com_pesqueras_lt`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_com_pesqueras_lt)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 210
- **Extensión WGS84:** `[-70.806255, -16.59505, -68.569731, -15.130086]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_com_pesqueras_lt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bio_com_pesqueras_lt) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_com_pesqueras_lt`).
[^metadata]: Metadatos de geonode:bio_com_pesqueras_lt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_com_pesqueras_lt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_com_pesqueras_lt/datapackage.json`).
