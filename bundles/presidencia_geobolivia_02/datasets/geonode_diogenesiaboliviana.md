---
type: "Dataset"
title: "diogenesiaboliviana"
description: "Capa vectorial geonode:diogenesiaboliviana de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaboliviana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaboliviana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaboliviana/metadata.json"
    title: "Metadatos de geonode:diogenesiaboliviana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaboliviana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "diogenesiaboliviana"
    alt_label:
      - "geonode:diogenesiaboliviana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaboliviana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaboliviana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 47898
      sha256: "967e6684bca1da77b18d40d5bfef8ae861931d2e5d1d9a5822db962b9caddc7c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaboliviana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1327800
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaboliviana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87429
      sha256: "eea1c8f5ffda64e294001a2e2ee268c73e20ff20061dd11377a99379430dc427"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaboliviana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaboliviana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaboliviana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.091661, -16.866664, -66.808327, -14.099998]
---

# diogenesiaboliviana

Capa vectorial geonode:diogenesiaboliviana de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:diogenesiaboliviana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaboliviana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaboliviana)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1748
- **Extensión WGS84:** `[-69.091661, -16.866664, -66.808327, -14.099998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaboliviana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaboliviana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaboliviana`).
[^metadata]: Metadatos de geonode:diogenesiaboliviana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaboliviana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaboliviana/datapackage.json`).
