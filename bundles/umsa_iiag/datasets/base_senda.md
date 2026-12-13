---
type: "Dataset"
title: "Senda"
description: "Capa vectorial base:Senda de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_base_senda"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_base_senda)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_senda/metadata.json"
    title: "Metadatos de base:Senda en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_senda/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Senda"
    alt_label:
      - "base:Senda"
      - "geodatosbolivia_umsa_iiag_base_senda"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_base_senda/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 44064772
      sha256: "cc9824ce648f0b8ab76d97ffe74d6fa798c6e6d75fd938167e006f71b75ede47"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_base_senda/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 133660113
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_base_senda/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 12538186
      sha256: "14cb0c37e6be7ca4b9534355475c3487b79e2cd72bc297c88edcc06aa6cade10"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_senda/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_senda/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_senda/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.623095, -22.872014, -57.502823, -9.789566]
---

# Senda

Capa vectorial base:Senda de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `base:Senda`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_base_senda`](https://archive.org/details/geodatosbolivia_umsa_iiag_base_senda)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 72295
- **Extensión WGS84:** `[-69.623095, -22.872014, -57.502823, -9.789566]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_senda/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_base_senda) (`https://archive.org/details/geodatosbolivia_umsa_iiag_base_senda`).
[^metadata]: Metadatos de base:Senda en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_senda/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_senda/datapackage.json`).
