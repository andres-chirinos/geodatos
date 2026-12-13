---
type: "Dataset"
title: "Geologia"
description: "Capa vectorial biofisico:Geologia de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_geologia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_biofisico_geologia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_geologia/metadata.json"
    title: "Metadatos de biofisico:Geologia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_geologia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Geologia"
    alt_label:
      - "biofisico:Geologia"
      - "geodatosbolivia_umsa_iiag_biofisico_geologia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_geologia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3541428
      sha256: "7dcab4fe2e4982fbdd89698eaf88e28d019d34a85da0d5153afbf1ec4c8cf1b4"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_geologia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12021421
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_geologia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1581982
      sha256: "e6e99883fe2d6cb6a7b6ea40747a030359ea366ee29bcea8454f4f8cc0753938"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_geologia/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_geologia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_geologia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.668958, -22.909704, -57.458124, -9.68802]
---

# Geologia

Capa vectorial biofisico:Geologia de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `biofisico:Geologia`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_biofisico_geologia`](https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_geologia)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2658
- **Extensión WGS84:** `[-69.668958, -22.909704, -57.458124, -9.68802]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_geologia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_biofisico_geologia) (`https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_geologia`).
[^metadata]: Metadatos de biofisico:Geologia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_geologia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_geologia/datapackage.json`).
