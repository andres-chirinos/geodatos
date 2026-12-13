---
type: "Dataset"
title: "fuchsiafurfuracea"
description: "Capa vectorial geonode:fuchsiafurfuracea de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiafurfuracea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fuchsiafurfuracea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiafurfuracea/metadata.json"
    title: "Metadatos de geonode:fuchsiafurfuracea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiafurfuracea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "fuchsiafurfuracea"
    alt_label:
      - "geonode:fuchsiafurfuracea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_fuchsiafurfuracea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiafurfuracea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46464
      sha256: "335069dccde353e32305157e4eaa490bd6392ab46e07a88f4a7a7a8ce6252877"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiafurfuracea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1233380
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiafurfuracea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70951
      sha256: "9b6068f7eb246aedc9918d2a54beac48b5f1b4e1c1a55ff53d6c1b0b21d4e3ef"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiafurfuracea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiafurfuracea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiafurfuracea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.299994, -17.274998, -65.766661, -12.266664]
---

# fuchsiafurfuracea

Capa vectorial geonode:fuchsiafurfuracea de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:fuchsiafurfuracea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_fuchsiafurfuracea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiafurfuracea)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1288
- **Extensión WGS84:** `[-72.299994, -17.274998, -65.766661, -12.266664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiafurfuracea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fuchsiafurfuracea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiafurfuracea`).
[^metadata]: Metadatos de geonode:fuchsiafurfuracea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiafurfuracea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiafurfuracea/datapackage.json`).
