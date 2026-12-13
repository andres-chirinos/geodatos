---
type: "Dataset"
title: "departamentos"
description: "Capa vectorial limites:departamentos de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_limites_departamentos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_limites_departamentos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_departamentos/metadata.json"
    title: "Metadatos de limites:departamentos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_departamentos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "departamentos"
    alt_label:
      - "limites:departamentos"
      - "geodatosbolivia_umsa_iiag_limites_departamentos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_limites_departamentos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1916418
      sha256: "6eafbddd70405674dc59d32fac72efaaf11c80bc1776d356ea98a7ae4ed2d47e"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_limites_departamentos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5601153
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_limites_departamentos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 288884
      sha256: "1541ffbd50cb7040247dc1d5f9353ceffdd51479135bf37df133f251d8b2e794"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_departamentos/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_departamentos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_departamentos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# departamentos

Capa vectorial limites:departamentos de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `limites:departamentos`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_limites_departamentos`](https://archive.org/details/geodatosbolivia_umsa_iiag_limites_departamentos)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_departamentos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_limites_departamentos) (`https://archive.org/details/geodatosbolivia_umsa_iiag_limites_departamentos`).
[^metadata]: Metadatos de limites:departamentos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_departamentos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_departamentos/datapackage.json`).
