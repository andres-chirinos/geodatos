---
type: "Dataset"
title: "Plus_Bol_wgs84"
description: "Capa vectorial plus:Plus Bolivia de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_bolivia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_bolivia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_bolivia/metadata.json"
    title: "Metadatos de plus:Plus Bolivia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_bolivia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plus_Bol_wgs84"
    alt_label:
      - "plus:Plus Bolivia"
      - "geodatosbolivia_umsa_iiag_plus_plus_bolivia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_bolivia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9096443
      sha256: "c154003ed2c5dc0c9cac69756d9008c09e4215dd8c7700ffd35a5cc6331cf7cd"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_bolivia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25405505
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_bolivia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3991891
      sha256: "a2c47afc35d2cf7452ab3d5cc0edf8e0385693371ef0367cda1c21b57a2fdad5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_bolivia/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_bolivia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_bolivia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.641021, -22.908476, -57.452627, -9.655049]
---

# Plus_Bol_wgs84

Capa vectorial plus:Plus Bolivia de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `plus:Plus Bolivia`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_plus_plus_bolivia`](https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_bolivia)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-69.641021, -22.908476, -57.452627, -9.655049]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_bolivia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_bolivia) (`https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_bolivia`).
[^metadata]: Metadatos de plus:Plus Bolivia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_bolivia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_bolivia/datapackage.json`).
