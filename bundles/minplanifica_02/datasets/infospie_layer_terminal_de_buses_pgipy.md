---
type: "Dataset"
title: "layer_terminal_de_buses_pgipy"
description: "Capa vectorial infospie:layer_terminal_de_buses_pgipy de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_terminal_de_buses_pgipy"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_terminal_de_buses_pgipy)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_terminal_de_buses_pgipy/metadata.json"
    title: "Metadatos de infospie:layer_terminal_de_buses_pgipy en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_terminal_de_buses_pgipy/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_terminal_de_buses_pgipy"
    alt_label:
      - "infospie:layer_terminal_de_buses_pgipy"
      - "geodatosbolivia_minplanifica_infospie_layer_terminal_de_buses_pgipy"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_terminal_de_buses_pgipy/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4550
      sha256: "d7b4baa62cb4bffa15eb0f9bd7a0ee2ed6f3da3db1450057db8f4e3917396cab"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_terminal_de_buses_pgipy/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8374
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_terminal_de_buses_pgipy/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_terminal_de_buses_pgipy/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_terminal_de_buses_pgipy/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_terminal_de_buses_pgipy/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.755084, -22.734296, -57.715417, -10.850002]
---

# layer_terminal_de_buses_pgipy

Capa vectorial infospie:layer_terminal_de_buses_pgipy de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_terminal_de_buses_pgipy`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_terminal_de_buses_pgipy`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_terminal_de_buses_pgipy)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-68.755084, -22.734296, -57.715417, -10.850002]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_terminal_de_buses_pgipy/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_terminal_de_buses_pgipy) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_terminal_de_buses_pgipy`).
[^metadata]: Metadatos de infospie:layer_terminal_de_buses_pgipy en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_terminal_de_buses_pgipy/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_terminal_de_buses_pgipy/datapackage.json`).
