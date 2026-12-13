---
type: "Dataset"
title: "vias_secundarias"
description: "Capa vectorial pnot:vias_secundarias de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_vias_secundarias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_vias_secundarias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_secundarias/metadata.json"
    title: "Metadatos de pnot:vias_secundarias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_secundarias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vias_secundarias"
    alt_label:
      - "pnot:vias_secundarias"
      - "geodatosbolivia_minplanifica_pnot_vias_secundarias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_vias_secundarias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12456774
      sha256: "ef4510d8b872426d80b0a03320a2503bd65a8d1ab01c92cee84aebf22066ac57"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_vias_secundarias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41226271
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_vias_secundarias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3759025
      sha256: "75155826955151f381ac652244b6af8b40c346537d295a14411e2a6259eeb0c4"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_secundarias/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_secundarias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_secundarias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.616746, -22.880832, -57.484357, -10.058502]
---

# vias_secundarias

Capa vectorial pnot:vias_secundarias de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:vias_secundarias`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_vias_secundarias`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_vias_secundarias)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5516
- **Extensión WGS84:** `[-69.616746, -22.880832, -57.484357, -10.058502]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_secundarias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_vias_secundarias) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_vias_secundarias`).
[^metadata]: Metadatos de pnot:vias_secundarias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_secundarias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_secundarias/datapackage.json`).
