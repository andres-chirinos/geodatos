---
type: "Dataset"
title: "Lotes fuera de linea"
description: "Lotes de catastro fuera de linea."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_lotes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes/metadata.json"
    title: "Metadatos de catastro:lotes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lotes fuera de linea"
    alt_label:
      - "catastro:lotes"
      - "geodatosbolivia_lapaz_sit_catastro_lotes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 705837
      sha256: "7fb9fcc7dff0d4a88e84070555b6134b3bae58b62ab1c33c1e2a74c6f7d02bdc"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3106846
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 305526
      sha256: "c26cb4a0c3886368f209e24edaab8b1cf4c45aec306c3b8c2505fb0dc3ad692d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169288, -16.551495, -68.034169, -16.440103]
---

# Lotes fuera de linea

Lotes de catastro fuera de linea.

## Ficha técnica

- **Capa original:** `catastro:lotes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_catastro_lotes`](https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotes)[^archive]
- **Fecha de archivado:** `2026-09-21`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.169288, -16.551495, -68.034169, -16.440103]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_lotes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotes`).
[^metadata]: Metadatos de catastro:lotes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes/datapackage.json`).
