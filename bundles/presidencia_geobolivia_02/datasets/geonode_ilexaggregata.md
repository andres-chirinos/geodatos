---
type: "Dataset"
title: "ilexaggregata"
description: "Capa vectorial geonode:ilexaggregata de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexaggregata"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilexaggregata)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexaggregata/metadata.json"
    title: "Metadatos de geonode:ilexaggregata en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexaggregata/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ilexaggregata"
    alt_label:
      - "geonode:ilexaggregata"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ilexaggregata"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexaggregata/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 79558
      sha256: "09c9ff8a8e9b6ffe37a0bd434fd7857dd548579bfac775d4261eb79115f65526"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexaggregata/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2545960
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexaggregata/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106492
      sha256: "e8836b803c29f46b199f049be4f7a0396925ee6e6875f7e7f0a8d23a820f08a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexaggregata/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexaggregata/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexaggregata/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.299995, -18.108331, -59.358327, -8.483331]
---

# ilexaggregata

Capa vectorial geonode:ilexaggregata de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ilexaggregata`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ilexaggregata`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexaggregata)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1208
- **Extensión WGS84:** `[-76.299995, -18.108331, -59.358327, -8.483331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexaggregata/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilexaggregata) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexaggregata`).
[^metadata]: Metadatos de geonode:ilexaggregata en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexaggregata/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexaggregata/datapackage.json`).
