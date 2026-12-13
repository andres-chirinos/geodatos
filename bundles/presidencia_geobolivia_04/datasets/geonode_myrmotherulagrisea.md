---
type: "Dataset"
title: "myrmotherulagrisea"
description: "Capa vectorial geonode:myrmotherulagrisea de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_myrmotherulagrisea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_myrmotherulagrisea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myrmotherulagrisea/metadata.json"
    title: "Metadatos de geonode:myrmotherulagrisea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myrmotherulagrisea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "myrmotherulagrisea"
    alt_label:
      - "geonode:myrmotherulagrisea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_myrmotherulagrisea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_myrmotherulagrisea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 71625
      sha256: "44cdc6cc1f5793e2ee58db8c9e5defa3561a79338fe6f8adb2283479710ba01d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_myrmotherulagrisea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1982428
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_myrmotherulagrisea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99519
      sha256: "9155429cb8ee1ddeb1f0a5a1df86421ccec941747bf299df507658c2d867e7fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myrmotherulagrisea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myrmotherulagrisea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myrmotherulagrisea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.291661, -18.033331, -63.333327, -13.733331]
---

# myrmotherulagrisea

Capa vectorial geonode:myrmotherulagrisea de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:myrmotherulagrisea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_myrmotherulagrisea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_myrmotherulagrisea)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1568
- **Extensión WGS84:** `[-69.291661, -18.033331, -63.333327, -13.733331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myrmotherulagrisea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_myrmotherulagrisea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_myrmotherulagrisea`).
[^metadata]: Metadatos de geonode:myrmotherulagrisea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myrmotherulagrisea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myrmotherulagrisea/datapackage.json`).
