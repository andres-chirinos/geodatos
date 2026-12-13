---
type: "Dataset"
title: "Fallas"
description: "Capa vectorial biofisico:Fallas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_fallas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_biofisico_fallas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_fallas/metadata.json"
    title: "Metadatos de biofisico:Fallas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_fallas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fallas"
    alt_label:
      - "biofisico:Fallas"
      - "geodatosbolivia_umsa_iiag_biofisico_fallas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_fallas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 898389
      sha256: "6ae06ee365baca8cbcae3775493bf6d3fa8d23723d9fccb1a1444ee616188de8"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_fallas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2263430
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_fallas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 302793
      sha256: "dbbb129805a198bcee4656843517cbefeeeae453b0cd13780f3eeca2fa4a1a00"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_fallas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_fallas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_fallas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.497983, -22.885401, -57.76888, -13.508393]
---

# Fallas

Capa vectorial biofisico:Fallas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `biofisico:Fallas`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_biofisico_fallas`](https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_fallas)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3748
- **Extensión WGS84:** `[-69.497983, -22.885401, -57.76888, -13.508393]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_fallas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_biofisico_fallas) (`https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_fallas`).
[^metadata]: Metadatos de biofisico:Fallas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_fallas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_fallas/datapackage.json`).
