---
type: "Dataset"
title: "terminal_buses"
description: "Capa vectorial pnot:terminal_buses de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_terminal_buses"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_terminal_buses)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_terminal_buses/metadata.json"
    title: "Metadatos de pnot:terminal_buses en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_terminal_buses/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "terminal_buses"
    alt_label:
      - "pnot:terminal_buses"
      - "geodatosbolivia_minplanifica_pnot_terminal_buses"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_terminal_buses/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4471
      sha256: "b33048b5f5dc0f7609605194d953c2d220e7d8558393a545d108cfb14c34c8f5"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_terminal_buses/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7894
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_terminal_buses/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20722
      sha256: "a466f91348d8c2bb036dbb757ac71b79e85186ac9b20009b582d89b7e41d2ef0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_terminal_buses/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_terminal_buses/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_terminal_buses/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.755084, -22.734296, -57.715417, -10.850002]
---

# terminal_buses

Capa vectorial pnot:terminal_buses de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:terminal_buses`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_terminal_buses`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_terminal_buses)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-68.755084, -22.734296, -57.715417, -10.850002]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_terminal_buses/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_terminal_buses) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_terminal_buses`).
[^metadata]: Metadatos de pnot:terminal_buses en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_terminal_buses/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_terminal_buses/datapackage.json`).
