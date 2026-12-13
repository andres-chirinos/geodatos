---
type: "Dataset"
title: "Capitales Municipales"
description: "Capa vectorial Poblaciones:Capitales Municipales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_poblaciones_capitales_municipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_poblaciones_capitales_municipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_municipales/metadata.json"
    title: "Metadatos de Poblaciones:Capitales Municipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_municipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Capitales Municipales"
    alt_label:
      - "Poblaciones:Capitales Municipales"
      - "geodatosbolivia_umsa_iiag_poblaciones_capitales_municipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_poblaciones_capitales_municipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25602
      sha256: "e9958ce1668de3064c90da815db651586819b29c857ba42f5e37f5d2749e9e7b"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_poblaciones_capitales_municipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 123632
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_poblaciones_capitales_municipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37630
      sha256: "9f0c246831504931dd47721f9b5f5be9874c1ba833f8593f8359ad184afd6c5a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_municipales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_municipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_municipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567313, -22.733069, -57.716281, -10.0592]
---

# Capitales Municipales

Capa vectorial Poblaciones:Capitales Municipales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Poblaciones:Capitales Municipales`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_poblaciones_capitales_municipales`](https://archive.org/details/geodatosbolivia_umsa_iiag_poblaciones_capitales_municipales)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.567313, -22.733069, -57.716281, -10.0592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_municipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_poblaciones_capitales_municipales) (`https://archive.org/details/geodatosbolivia_umsa_iiag_poblaciones_capitales_municipales`).
[^metadata]: Metadatos de Poblaciones:Capitales Municipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_municipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_municipales/datapackage.json`).
