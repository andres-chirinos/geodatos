---
type: "Dataset"
title: "Estructura vial"
description: "Estructura y registro vial de la ciudad de La Paz"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_vias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_vias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vias/metadata.json"
    title: "Metadatos de sit:vias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estructura vial"
    alt_label:
      - "sit:vias"
      - "geodatosbolivia_lapaz_sit_alt_sit_vias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_vias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2233221
      sha256: "4b599fc759e2b2eab8819617a3f98ffe9a0b0364b845dc0b9c994d9b8643a0af"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_vias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18688190
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_vias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 956665
      sha256: "e79faf53e77d6746305047871831221aafdccc50ffe252191cb052a6a77f0769"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171094, -16.6152, -68.008089, -16.402924]
---

# Estructura vial

Estructura y registro vial de la ciudad de La Paz

## Ficha técnica

- **Capa original:** `sit:vias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_vias`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_vias)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 26055
- **Extensión WGS84:** `[-68.171094, -16.6152, -68.008089, -16.402924]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_vias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_vias`).
[^metadata]: Metadatos de sit:vias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vias/datapackage.json`).
