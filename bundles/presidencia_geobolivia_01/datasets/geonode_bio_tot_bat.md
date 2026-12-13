---
type: "Dataset"
title: "bio_tot_bat"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_bat"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_bat)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_bat/metadata.json"
    title: "Metadatos de geonode:bio_tot_bat en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_bat/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bio_tot_bat"
    alt_label:
      - "geonode:bio_tot_bat"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_bat"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_bat/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 247405
      sha256: "7361bb56e7d24a63ccd241d2c3c55b8a07d25494ab3e2acbfb4dff671bfe972a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_bat/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 566138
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_bat/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_bat/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_bat/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.037087, -16.596857, -68.568898, -15.111408]
---

# bio_tot_bat

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:bio_tot_bat`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_bat`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_bat)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-70.037087, -16.596857, -68.568898, -15.111408]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_bat/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_bat) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_bat`).
[^metadata]: Metadatos de geonode:bio_tot_bat en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_bat/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_bat/datapackage.json`).
