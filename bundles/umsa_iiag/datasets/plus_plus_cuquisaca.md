---
type: "Dataset"
title: "Plus_chuquisaca_dpa"
description: "Capa vectorial plus:Plus Cuquisaca de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_cuquisaca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_cuquisaca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_cuquisaca/metadata.json"
    title: "Metadatos de plus:Plus Cuquisaca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_cuquisaca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plus_chuquisaca_dpa"
    alt_label:
      - "plus:Plus Cuquisaca"
      - "geodatosbolivia_umsa_iiag_plus_plus_cuquisaca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_cuquisaca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 981147
      sha256: "6028c85bdd7011d69ff10dad4c7aac33eefb34891f9d4e6af8e3821f96c6771a"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_cuquisaca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3397063
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_cuquisaca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 373627
      sha256: "13f4056c4608d915225892d691ed6fe9ad2b87799c87061753df734ba5c4085d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_cuquisaca/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_cuquisaca/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_cuquisaca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.69334, -21.512463, -62.195997, -18.344632]
---

# Plus_chuquisaca_dpa

Capa vectorial plus:Plus Cuquisaca de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `plus:Plus Cuquisaca`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_plus_plus_cuquisaca`](https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_cuquisaca)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 424
- **Extensión WGS84:** `[-65.69334, -21.512463, -62.195997, -18.344632]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_cuquisaca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_cuquisaca) (`https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_cuquisaca`).
[^metadata]: Metadatos de plus:Plus Cuquisaca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_cuquisaca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_cuquisaca/datapackage.json`).
