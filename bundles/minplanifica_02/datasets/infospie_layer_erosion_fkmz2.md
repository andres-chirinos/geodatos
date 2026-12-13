---
type: "Dataset"
title: "layer_erosion_fkmz2"
description: "Capa vectorial infospie:layer_erosion_fkmz2 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_erosion_fkmz2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_erosion_fkmz2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_erosion_fkmz2/metadata.json"
    title: "Metadatos de infospie:layer_erosion_fkmz2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_erosion_fkmz2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_erosion_fkmz2"
    alt_label:
      - "infospie:layer_erosion_fkmz2"
      - "geodatosbolivia_minplanifica_infospie_layer_erosion_fkmz2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_erosion_fkmz2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5005031
      sha256: "9f1b14481557d00d9ca8a353567111da9b83457319c7e439fb57254d2940e90d"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_erosion_fkmz2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17759737
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_erosion_fkmz2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1098187
      sha256: "764143e299a5855236c4cdf9e085812135d6f320a2a2fb40f3ef22cb7ef22d13"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_erosion_fkmz2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_erosion_fkmz2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_erosion_fkmz2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040303, -22.917976, -57.697821, -14.759148]
---

# layer_erosion_fkmz2

Capa vectorial infospie:layer_erosion_fkmz2 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_erosion_fkmz2`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_erosion_fkmz2`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_erosion_fkmz2)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1090
- **Extensión WGS84:** `[-70.040303, -22.917976, -57.697821, -14.759148]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_erosion_fkmz2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_erosion_fkmz2) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_erosion_fkmz2`).
[^metadata]: Metadatos de infospie:layer_erosion_fkmz2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_erosion_fkmz2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_erosion_fkmz2/datapackage.json`).
