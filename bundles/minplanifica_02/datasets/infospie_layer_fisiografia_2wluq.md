---
type: "Dataset"
title: "layer_fisiografia_2wluq"
description: "Capa vectorial infospie:layer_fisiografia_2wluq de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_fisiografia_2wluq"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_fisiografia_2wluq)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_fisiografia_2wluq/metadata.json"
    title: "Metadatos de infospie:layer_fisiografia_2wluq en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_fisiografia_2wluq/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_fisiografia_2wluq"
    alt_label:
      - "infospie:layer_fisiografia_2wluq"
      - "geodatosbolivia_minplanifica_infospie_layer_fisiografia_2wluq"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_fisiografia_2wluq/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15505653
      sha256: "76dbb7995ff732852712cc77f5d7f9c54cd645ac48db35e1ecb24b4eaa5f530e"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_fisiografia_2wluq/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55088554
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_fisiografia_2wluq/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5705680
      sha256: "a40f422f975e3cb3bbe1644225ff93445d534a53d950821e154f0b05a1315a90"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_fisiografia_2wluq/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_fisiografia_2wluq/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_fisiografia_2wluq/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# layer_fisiografia_2wluq

Capa vectorial infospie:layer_fisiografia_2wluq de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_fisiografia_2wluq`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_fisiografia_2wluq`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_fisiografia_2wluq)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2705
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_fisiografia_2wluq/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_fisiografia_2wluq) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_fisiografia_2wluq`).
[^metadata]: Metadatos de infospie:layer_fisiografia_2wluq en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_fisiografia_2wluq/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_fisiografia_2wluq/datapackage.json`).
