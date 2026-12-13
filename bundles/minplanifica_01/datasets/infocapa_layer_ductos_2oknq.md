---
type: "Dataset"
title: "layer_ductos_2oknq"
description: "Capa vectorial infocapa:layer_ductos_2oknq de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ductos_2oknq"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ductos_2oknq)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ductos_2oknq/metadata.json"
    title: "Metadatos de infocapa:layer_ductos_2oknq en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ductos_2oknq/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_ductos_2oknq"
    alt_label:
      - "infocapa:layer_ductos_2oknq"
      - "geodatosbolivia_minplanifica_infocapa_layer_ductos_2oknq"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ductos_2oknq/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2179073
      sha256: "219fde4cc03dfc84e0c3305c76c2bc59fe965a7ee1e380cf21dceb4b7161294c"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ductos_2oknq/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8981719
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ductos_2oknq/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 127091
      sha256: "41ab2920c0031c1a4019ed40605e86acffbefab2d866a533e00d1b1230a739e2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ductos_2oknq/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ductos_2oknq/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ductos_2oknq/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.324384, -22.044626, -57.816934, -16.306835]
---

# layer_ductos_2oknq

Capa vectorial infocapa:layer_ductos_2oknq de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_ductos_2oknq`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_ductos_2oknq`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ductos_2oknq)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 457
- **Extensión WGS84:** `[-70.324384, -22.044626, -57.816934, -16.306835]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ductos_2oknq/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ductos_2oknq) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ductos_2oknq`).
[^metadata]: Metadatos de infocapa:layer_ductos_2oknq en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ductos_2oknq/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ductos_2oknq/datapackage.json`).
