---
type: "Dataset"
title: "b_ancha_r"
description: "Capa vectorial geonode:b_ancha_r de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_b_ancha_r"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_b_ancha_r)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_b_ancha_r/metadata.json"
    title: "Metadatos de geonode:b_ancha_r en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_b_ancha_r/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "b_ancha_r"
    alt_label:
      - "geonode:b_ancha_r"
      - "geodatosbolivia_presidencia_geobolivia_geonode_b_ancha_r"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_b_ancha_r/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23027
      sha256: "fdaaff3bc1a9750419ea27ae0fa5ad963b7c61424fa40d6d087536b4bd3f72c5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_b_ancha_r/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 116200
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_b_ancha_r/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30581
      sha256: "50d70a77e2751d4d18c5a403650195b4dfba5d09355d2d61935c5d3e64c6b42b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_b_ancha_r/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_b_ancha_r/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_b_ancha_r/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.44, -22.67, -57.71, -10.54]
---

# b_ancha_r

Capa vectorial geonode:b_ancha_r de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:b_ancha_r`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_b_ancha_r`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_b_ancha_r)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 316
- **Extensión WGS84:** `[-69.44, -22.67, -57.71, -10.54]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_b_ancha_r/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_b_ancha_r) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_b_ancha_r`).
[^metadata]: Metadatos de geonode:b_ancha_r en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_b_ancha_r/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_b_ancha_r/datapackage.json`).
