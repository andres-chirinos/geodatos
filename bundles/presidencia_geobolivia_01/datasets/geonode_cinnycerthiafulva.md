---
type: "Dataset"
title: "cinnycerthiafulva"
description: "Capa vectorial geonode:cinnycerthiafulva de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cinnycerthiafulva"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cinnycerthiafulva)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinnycerthiafulva/metadata.json"
    title: "Metadatos de geonode:cinnycerthiafulva en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinnycerthiafulva/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cinnycerthiafulva"
    alt_label:
      - "geonode:cinnycerthiafulva"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cinnycerthiafulva"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cinnycerthiafulva/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 113311
      sha256: "490681b408033a9967cf014da0bdad5fbed0d0335d5dbd5035b854efdeb850ec"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cinnycerthiafulva/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2994348
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cinnycerthiafulva/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 147433
      sha256: "bcd7f1d62c64cd407c38627e1ea78406f4028a1d842bd74313201fc65429663c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinnycerthiafulva/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinnycerthiafulva/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinnycerthiafulva/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-74.041661, -17.424998, -65.399994, -11.299997]
---

# cinnycerthiafulva

Capa vectorial geonode:cinnycerthiafulva de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cinnycerthiafulva`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cinnycerthiafulva`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cinnycerthiafulva)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2776
- **Extensión WGS84:** `[-74.041661, -17.424998, -65.399994, -11.299997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinnycerthiafulva/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cinnycerthiafulva) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cinnycerthiafulva`).
[^metadata]: Metadatos de geonode:cinnycerthiafulva en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinnycerthiafulva/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinnycerthiafulva/datapackage.json`).
