---
type: "Dataset"
title: "ilexherzogii"
description: "Capa vectorial geonode:ilexherzogii de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexherzogii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilexherzogii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexherzogii/metadata.json"
    title: "Metadatos de geonode:ilexherzogii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexherzogii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ilexherzogii"
    alt_label:
      - "geonode:ilexherzogii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ilexherzogii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexherzogii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4961
      sha256: "fc05ee730bdb4293690387185b1c25ab42293459423fcc90446ee12c35e6e1a8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexherzogii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 64240
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexherzogii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23304
      sha256: "fd0441ac371c43ee461fbcbb93aa1e9b63a3d682ff41ca2ecbcb2d3c9550bdc5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexherzogii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexherzogii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexherzogii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.908327, -18.141664, -63.574994, -17.516664]
---

# ilexherzogii

Capa vectorial geonode:ilexherzogii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ilexherzogii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ilexherzogii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexherzogii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-64.908327, -18.141664, -63.574994, -17.516664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexherzogii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilexherzogii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexherzogii`).
[^metadata]: Metadatos de geonode:ilexherzogii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexherzogii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexherzogii/datapackage.json`).
