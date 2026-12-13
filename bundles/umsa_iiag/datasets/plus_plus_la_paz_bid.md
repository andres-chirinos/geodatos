---
type: "Dataset"
title: "PLUS_LaPaz_BID"
description: "Capa vectorial plus:PLUS La Paz BID de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "umsa_iiag"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_la_paz_bid"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_la_paz_bid)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_bid/metadata.json"
    title: "Metadatos de plus:PLUS La Paz BID en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_bid/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PLUS_LaPaz_BID"
    alt_label:
      - "plus:PLUS La Paz BID"
      - "geodatosbolivia_umsa_iiag_plus_plus_la_paz_bid"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_la_paz_bid/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 742414
      sha256: "1ff73af7fb2df441e7ae3fab56b8857ebe5559b59a4ac43adceb9f0aea95fb25"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_la_paz_bid/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2241211
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_la_paz_bid/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 251289
      sha256: "48e1e73a37ed5bf06fc316c1ff98d88f0070ad7b509c8d0e6a70d3115ac6795c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/umsa_iiag.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_bid/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_bid/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_bid/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.088481, -16.911922, -66.72359, -11.8429]
---

# PLUS_LaPaz_BID

Capa vectorial plus:PLUS La Paz BID de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `plus:PLUS La Paz BID`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_plus_plus_la_paz_bid`](https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_la_paz_bid)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 156
- **Extensión WGS84:** `[-69.088481, -16.911922, -66.72359, -11.8429]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_bid/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_la_paz_bid) (`https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_la_paz_bid`).
[^metadata]: Metadatos de plus:PLUS La Paz BID en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_bid/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_bid/datapackage.json`).
