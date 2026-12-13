---
type: "Dataset"
title: "layer_bosques_2013_tz1y8"
description: "Capa vectorial infocapa:layer_bosques_2013_tz1y8 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_bosques_2013_tz1y8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_bosques_2013_tz1y8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_bosques_2013_tz1y8/metadata.json"
    title: "Metadatos de infocapa:layer_bosques_2013_tz1y8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_bosques_2013_tz1y8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_bosques_2013_tz1y8"
    alt_label:
      - "infocapa:layer_bosques_2013_tz1y8"
      - "geodatosbolivia_minplanifica_infocapa_layer_bosques_2013_tz1y8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_bosques_2013_tz1y8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 125547708
      sha256: "a9e758b757ebba70fdd12b04c522decf0412110dafa426421d0873d8af8882c5"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_bosques_2013_tz1y8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 413372940
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_bosques_2013_tz1y8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56040414
      sha256: "8d43ec8f8c96993ca2a1dd20f76b81aa09482e318e350ab896b0e016c55b96be"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_bosques_2013_tz1y8/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_bosques_2013_tz1y8/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_bosques_2013_tz1y8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574242, -22.879171, -57.462577, -9.675612]
---

# layer_bosques_2013_tz1y8

Capa vectorial infocapa:layer_bosques_2013_tz1y8 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_bosques_2013_tz1y8`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_bosques_2013_tz1y8`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_bosques_2013_tz1y8)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 249315
- **Extensión WGS84:** `[-69.574242, -22.879171, -57.462577, -9.675612]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_bosques_2013_tz1y8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_bosques_2013_tz1y8) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_bosques_2013_tz1y8`).
[^metadata]: Metadatos de infocapa:layer_bosques_2013_tz1y8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_bosques_2013_tz1y8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_bosques_2013_tz1y8/datapackage.json`).
