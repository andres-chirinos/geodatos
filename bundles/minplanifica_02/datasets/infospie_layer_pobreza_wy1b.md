---
type: "Dataset"
title: "layer_pobreza_wy1b"
description: "Capa vectorial infospie:layer_pobreza_wy1b de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_pobreza_wy1b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_pobreza_wy1b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pobreza_wy1b/metadata.json"
    title: "Metadatos de infospie:layer_pobreza_wy1b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pobreza_wy1b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_pobreza_wy1b"
    alt_label:
      - "infospie:layer_pobreza_wy1b"
      - "geodatosbolivia_minplanifica_infospie_layer_pobreza_wy1b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_pobreza_wy1b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10960731
      sha256: "9c9d72ee19d7533b9d03f2461c9d0cc744bc5ef1e1485666128fd5dea8cfca9f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_pobreza_wy1b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56508087
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_pobreza_wy1b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3889657
      sha256: "3b02f1ab0add1aadeb74479a1bf185ef1c5dfc0d6fc03de75bca1189874413d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pobreza_wy1b/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pobreza_wy1b/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pobreza_wy1b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643693, -22.906568, -57.454693, -9.670568]
---

# layer_pobreza_wy1b

Capa vectorial infospie:layer_pobreza_wy1b de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_pobreza_wy1b`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_pobreza_wy1b`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_pobreza_wy1b)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1357
- **Extensión WGS84:** `[-69.643693, -22.906568, -57.454693, -9.670568]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pobreza_wy1b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_pobreza_wy1b) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_pobreza_wy1b`).
[^metadata]: Metadatos de infospie:layer_pobreza_wy1b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pobreza_wy1b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pobreza_wy1b/datapackage.json`).
