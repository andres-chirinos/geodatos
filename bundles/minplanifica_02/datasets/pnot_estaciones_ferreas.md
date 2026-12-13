---
type: "Dataset"
title: "estaciones_ferreas"
description: "Capa vectorial pnot:estaciones_ferreas de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_estaciones_ferreas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_estaciones_ferreas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_estaciones_ferreas/metadata.json"
    title: "Metadatos de pnot:estaciones_ferreas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_estaciones_ferreas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "estaciones_ferreas"
    alt_label:
      - "pnot:estaciones_ferreas"
      - "geodatosbolivia_minplanifica_pnot_estaciones_ferreas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_estaciones_ferreas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2611
      sha256: "18e4caed41be02341be6c97c8561a847e8ceea12bda8171c637b76466283fb20"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_estaciones_ferreas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2102
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_estaciones_ferreas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19492
      sha256: "c20d3a195abe2ec41c90e1ee0033e560adec972eab5d98b3159beba65941ff3f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_estaciones_ferreas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_estaciones_ferreas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_estaciones_ferreas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.109876, -22.083207, -57.714439, -17.792882]
---

# estaciones_ferreas

Capa vectorial pnot:estaciones_ferreas de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:estaciones_ferreas`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_estaciones_ferreas`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_estaciones_ferreas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-67.109876, -22.083207, -57.714439, -17.792882]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_estaciones_ferreas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_estaciones_ferreas) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_estaciones_ferreas`).
[^metadata]: Metadatos de pnot:estaciones_ferreas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_estaciones_ferreas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_estaciones_ferreas/datapackage.json`).
