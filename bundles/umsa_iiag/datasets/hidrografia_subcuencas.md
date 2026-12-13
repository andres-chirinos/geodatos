---
type: "Dataset"
title: "subcuencas"
description: "Capa vectorial Hidrografia:Subcuencas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_subcuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_subcuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_subcuencas/metadata.json"
    title: "Metadatos de Hidrografia:Subcuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_subcuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "subcuencas"
    alt_label:
      - "Hidrografia:Subcuencas"
      - "geodatosbolivia_umsa_iiag_hidrografia_subcuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_subcuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 772394
      sha256: "f247c3e806f8ca4978f28c8a9779b55e47fe86397530a9db39cb4d879d71a8a8"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_subcuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2375656
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_subcuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215058
      sha256: "25db62e1a07f2ad41d62078ffc2c4d72e76049a16eebf555b54f536aef18ef1c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_subcuencas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_subcuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_subcuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640125, -22.902296, -57.465709, -9.656503]
---

# subcuencas

Capa vectorial Hidrografia:Subcuencas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Hidrografia:Subcuencas`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_hidrografia_subcuencas`](https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_subcuencas)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 81
- **Extensión WGS84:** `[-69.640125, -22.902296, -57.465709, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_subcuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_subcuencas) (`https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_subcuencas`).
[^metadata]: Metadatos de Hidrografia:Subcuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_subcuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_subcuencas/datapackage.json`).
