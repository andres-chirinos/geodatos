---
type: "Dataset"
title: "pachystachysossolae"
description: "Capa vectorial geonode:pachystachysossolae de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pachystachysossolae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pachystachysossolae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pachystachysossolae/metadata.json"
    title: "Metadatos de geonode:pachystachysossolae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pachystachysossolae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pachystachysossolae"
    alt_label:
      - "geonode:pachystachysossolae"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pachystachysossolae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pachystachysossolae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 71358
      sha256: "a5e0a123d6f6692493af88ca92dff86e99f5dcfe8c9ec7fe65c641a80a588de5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pachystachysossolae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2028692
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pachystachysossolae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99449
      sha256: "67adbe812e346ed21d16f4e90960f57c87fa924f961ebb7f205caee3ca49bcd2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pachystachysossolae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pachystachysossolae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pachystachysossolae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.091661, -14.908331, -67.508327, -11.383331]
---

# pachystachysossolae

Capa vectorial geonode:pachystachysossolae de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:pachystachysossolae`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pachystachysossolae`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pachystachysossolae)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1812
- **Extensión WGS84:** `[-72.091661, -14.908331, -67.508327, -11.383331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pachystachysossolae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pachystachysossolae) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pachystachysossolae`).
[^metadata]: Metadatos de geonode:pachystachysossolae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pachystachysossolae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pachystachysossolae/datapackage.json`).
