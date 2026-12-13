---
type: "Dataset"
title: "Areas de Equipamiento"
description: "Areas de equipamiento general (historico)."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_areasequipamiento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_areasequipamiento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_areasequipamiento/metadata.json"
    title: "Metadatos de lapaz:areasequipamiento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_areasequipamiento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas de Equipamiento"
    alt_label:
      - "lapaz:areasequipamiento"
      - "geodatosbolivia_lapaz_sit_lapaz_areasequipamiento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_areasequipamiento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1235127
      sha256: "24520f6310418da6ccb6724cad9464d3d1fc394c4942964226506529be2edf9c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_areasequipamiento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4499561
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_areasequipamiento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 348456
      sha256: "48f1dd37169c8f73d47f50c57484134d7b7bd1025c8e03259c3f28e990f02a39"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_areasequipamiento/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_areasequipamiento/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_areasequipamiento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.217517, -16.55801, -68.02876, -16.402066]
---

# Areas de Equipamiento

Areas de equipamiento general (historico).

## Ficha técnica

- **Capa original:** `lapaz:areasequipamiento`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_areasequipamiento`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_areasequipamiento)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.217517, -16.55801, -68.02876, -16.402066]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_areasequipamiento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_areasequipamiento) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_areasequipamiento`).
[^metadata]: Metadatos de lapaz:areasequipamiento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_areasequipamiento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_areasequipamiento/datapackage.json`).
