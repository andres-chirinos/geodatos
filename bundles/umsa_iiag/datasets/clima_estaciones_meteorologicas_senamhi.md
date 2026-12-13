---
type: "Dataset"
title: "Estaciones Meteorologicas SENAMHI"
description: "Capa vectorial clima:Estaciones Meteorologicas SENAMHI de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_clima_estaciones_meteorologicas_senamhi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_clima_estaciones_meteorologicas_senamhi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_estaciones_meteorologicas_senamhi/metadata.json"
    title: "Metadatos de clima:Estaciones Meteorologicas SENAMHI en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_estaciones_meteorologicas_senamhi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones Meteorologicas SENAMHI"
    alt_label:
      - "clima:Estaciones Meteorologicas SENAMHI"
      - "geodatosbolivia_umsa_iiag_clima_estaciones_meteorologicas_senamhi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_estaciones_meteorologicas_senamhi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27179
      sha256: "d32b54a4504597e209263f7688b1e2334d314b9cf510496da0d9ca139d2bdee0"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_estaciones_meteorologicas_senamhi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 134893
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_estaciones_meteorologicas_senamhi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39367
      sha256: "0c5420a36dada69c2206a4b9eb236397441da1c1c23f94fb1bb2012a9ba5ed6e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_estaciones_meteorologicas_senamhi/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_estaciones_meteorologicas_senamhi/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_estaciones_meteorologicas_senamhi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.254444, -22.770833, -57.733333, -10.816831]
---

# Estaciones Meteorologicas SENAMHI

Capa vectorial clima:Estaciones Meteorologicas SENAMHI de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `clima:Estaciones Meteorologicas SENAMHI`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_clima_estaciones_meteorologicas_senamhi`](https://archive.org/details/geodatosbolivia_umsa_iiag_clima_estaciones_meteorologicas_senamhi)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 299
- **Extensión WGS84:** `[-69.254444, -22.770833, -57.733333, -10.816831]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_estaciones_meteorologicas_senamhi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_clima_estaciones_meteorologicas_senamhi) (`https://archive.org/details/geodatosbolivia_umsa_iiag_clima_estaciones_meteorologicas_senamhi`).
[^metadata]: Metadatos de clima:Estaciones Meteorologicas SENAMHI en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_estaciones_meteorologicas_senamhi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_estaciones_meteorologicas_senamhi/datapackage.json`).
