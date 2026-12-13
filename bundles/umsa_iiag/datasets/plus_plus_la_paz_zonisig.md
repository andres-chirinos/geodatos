---
type: "Dataset"
title: "PLUS_LaPaz_ZONISIG"
description: "Capa vectorial plus:PLUS La Paz ZONISIG de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_la_paz_zonisig"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_la_paz_zonisig)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_zonisig/metadata.json"
    title: "Metadatos de plus:PLUS La Paz ZONISIG en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_zonisig/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PLUS_LaPaz_ZONISIG"
    alt_label:
      - "plus:PLUS La Paz ZONISIG"
      - "geodatosbolivia_umsa_iiag_plus_plus_la_paz_zonisig"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_la_paz_zonisig/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 317297
      sha256: "7aa28e38b877e23bf0083778ab4dcdcdbe5329c415acc65f0dc937d800638ed6"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_la_paz_zonisig/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1014938
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_la_paz_zonisig/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 229512
      sha256: "3e3b44684ded6481e9f51b6c07265b729fdefc6a1fa850804d9af8f0e57dee07"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_zonisig/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_zonisig/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_zonisig/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644132, -18.059866, -67.461518, -14.655351]
---

# PLUS_LaPaz_ZONISIG

Capa vectorial plus:PLUS La Paz ZONISIG de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `plus:PLUS La Paz ZONISIG`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_plus_plus_la_paz_zonisig`](https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_la_paz_zonisig)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 226
- **Extensión WGS84:** `[-69.644132, -18.059866, -67.461518, -14.655351]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_zonisig/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_la_paz_zonisig) (`https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_la_paz_zonisig`).
[^metadata]: Metadatos de plus:PLUS La Paz ZONISIG en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_zonisig/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_la_paz_zonisig/datapackage.json`).
