---
type: "Dataset"
title: "granizada_curahuara"
description: "Capa vectorial geonode:granizada_curahuara de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_granizada_curahuara"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_granizada_curahuara)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granizada_curahuara/metadata.json"
    title: "Metadatos de geonode:granizada_curahuara en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granizada_curahuara/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "granizada_curahuara"
    alt_label:
      - "geonode:granizada_curahuara"
      - "geodatosbolivia_presidencia_geobolivia_geonode_granizada_curahuara"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_granizada_curahuara/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45027
      sha256: "f0ab5741e3c2ef38c20cdd85af7f8becc9e70cdc530ea85315e1134545335c65"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_granizada_curahuara/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 83638
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_granizada_curahuara/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35144
      sha256: "7c1835d7417b6652d0ad2463c0233dbd42e5afb0b4788b00eb03d7fd42f37d64"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granizada_curahuara/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granizada_curahuara/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granizada_curahuara/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.141271, -18.267692, -68.289231, -17.590064]
---

# granizada_curahuara

Capa vectorial geonode:granizada_curahuara de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:granizada_curahuara`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_granizada_curahuara`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_granizada_curahuara)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-69.141271, -18.267692, -68.289231, -17.590064]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granizada_curahuara/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_granizada_curahuara) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_granizada_curahuara`).
[^metadata]: Metadatos de geonode:granizada_curahuara en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granizada_curahuara/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granizada_curahuara/datapackage.json`).
