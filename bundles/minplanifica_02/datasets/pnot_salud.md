---
type: "Dataset"
title: "salud"
description: "Capa vectorial pnot:salud de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_salud/metadata.json"
    title: "Metadatos de pnot:salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "salud"
    alt_label:
      - "pnot:salud"
      - "geodatosbolivia_minplanifica_pnot_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 411420
      sha256: "9ade7a1b0b16c479b74e55c7908fc202825b6610908f4d1ab5ce2ac68a481c40"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2946869
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_salud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 113986
      sha256: "5225a132d98593eb53f61de419e1262ce8b7ae2b8644377be3b53fc16869be4c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_salud/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.563777, -22.851448, -57.705444, -9.704484]
---

# salud

Capa vectorial pnot:salud de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:salud`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_salud`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_salud)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4329
- **Extensión WGS84:** `[-69.563777, -22.851448, -57.705444, -9.704484]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_salud) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_salud`).
[^metadata]: Metadatos de pnot:salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_salud/datapackage.json`).
