---
type: "Dataset"
title: "Anticlinales"
description: "Capa vectorial biofisico:Anticlinales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_anticlinales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_biofisico_anticlinales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_anticlinales/metadata.json"
    title: "Metadatos de biofisico:Anticlinales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_anticlinales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Anticlinales"
    alt_label:
      - "biofisico:Anticlinales"
      - "geodatosbolivia_umsa_iiag_biofisico_anticlinales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_anticlinales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 913149
      sha256: "3410791ac8b923c67915a8a156b03650c18d2d7b3dfa5062d4ee1cca069974e1"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_anticlinales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2094011
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_anticlinales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144392
      sha256: "e6fcb0419359609f74002ca0ab18db7ef8b17922ec104af6834b8892e5648e06"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_anticlinales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_anticlinales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_anticlinales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.326506, -22.873046, -58.199047, -13.490151]
---

# Anticlinales

Capa vectorial biofisico:Anticlinales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `biofisico:Anticlinales`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_biofisico_anticlinales`](https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_anticlinales)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1195
- **Extensión WGS84:** `[-69.326506, -22.873046, -58.199047, -13.490151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_anticlinales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_biofisico_anticlinales) (`https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_anticlinales`).
[^metadata]: Metadatos de biofisico:Anticlinales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_anticlinales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_anticlinales/datapackage.json`).
