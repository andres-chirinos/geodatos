---
type: "Dataset"
title: "Plus_scz_dpa"
description: "Capa vectorial plus:Plus Santa Cruz de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_santa_cruz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_santa_cruz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_santa_cruz/metadata.json"
    title: "Metadatos de plus:Plus Santa Cruz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_santa_cruz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plus_scz_dpa"
    alt_label:
      - "plus:Plus Santa Cruz"
      - "geodatosbolivia_umsa_iiag_plus_plus_santa_cruz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_santa_cruz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2503297
      sha256: "d9c13868c7225feaaf3397c61309dfea0c193aaadccac978035a9fe062688603"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_santa_cruz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8679648
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_santa_cruz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 995568
      sha256: "be220dd820f46933aebac9e7e7015b7048e977141867776aad3599b5a372dd77"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_santa_cruz/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_santa_cruz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_santa_cruz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.841328, -20.468015, -57.456121, -13.493835]
---

# Plus_scz_dpa

Capa vectorial plus:Plus Santa Cruz de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `plus:Plus Santa Cruz`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_plus_plus_santa_cruz`](https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_santa_cruz)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 716
- **Extensión WGS84:** `[-64.841328, -20.468015, -57.456121, -13.493835]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_santa_cruz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_santa_cruz) (`https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_santa_cruz`).
[^metadata]: Metadatos de plus:Plus Santa Cruz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_santa_cruz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_santa_cruz/datapackage.json`).
