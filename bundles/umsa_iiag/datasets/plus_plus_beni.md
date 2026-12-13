---
type: "Dataset"
title: "Plus_beni_dpa"
description: "Capa vectorial plus:Plus Beni de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_beni"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_beni)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_beni/metadata.json"
    title: "Metadatos de plus:Plus Beni en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_beni/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plus_beni_dpa"
    alt_label:
      - "plus:Plus Beni"
      - "geodatosbolivia_umsa_iiag_plus_plus_beni"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_beni/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2475329
      sha256: "ad65b74ab7cd3f3f1ebbe48e68c3984ca3fc45c712356b2507c9af1c7508e704"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_beni/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11344941
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_beni/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1530057
      sha256: "be51ad37a633882e466a247a285bcd9bf2075a0a983fe0b570822e45f01ed761"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_beni/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_beni/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_beni/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.563599, -16.755337, -61.502197, -10.382342]
---

# Plus_beni_dpa

Capa vectorial plus:Plus Beni de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `plus:Plus Beni`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_plus_plus_beni`](https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_beni)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1420
- **Extensión WGS84:** `[-67.563599, -16.755337, -61.502197, -10.382342]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_beni/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_beni) (`https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_beni`).
[^metadata]: Metadatos de plus:Plus Beni en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_beni/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_beni/datapackage.json`).
