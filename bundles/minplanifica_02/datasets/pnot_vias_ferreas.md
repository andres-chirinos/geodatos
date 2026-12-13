---
type: "Dataset"
title: "vias_ferreas"
description: "Capa vectorial pnot:vias_ferreas de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_vias_ferreas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_vias_ferreas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_ferreas/metadata.json"
    title: "Metadatos de pnot:vias_ferreas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_ferreas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vias_ferreas"
    alt_label:
      - "pnot:vias_ferreas"
      - "geodatosbolivia_minplanifica_pnot_vias_ferreas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_vias_ferreas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 71971
      sha256: "7b1755c2b77d05536644e5eefbcf7d9f543315a959f9fef61e54b7c1a44658ce"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_vias_ferreas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 249694
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_vias_ferreas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46888
      sha256: "ed9583ea8e39d70da47cc0cc0eb3a62e4dbbbf8d9d16c545cfef5d34b59c49b2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_ferreas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_ferreas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_ferreas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.466812, -22.082996, -57.708393, -16.288176]
---

# vias_ferreas

Capa vectorial pnot:vias_ferreas de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:vias_ferreas`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_vias_ferreas`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_vias_ferreas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 80
- **Extensión WGS84:** `[-69.466812, -22.082996, -57.708393, -16.288176]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_ferreas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_vias_ferreas) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_vias_ferreas`).
[^metadata]: Metadatos de pnot:vias_ferreas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_ferreas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_vias_ferreas/datapackage.json`).
