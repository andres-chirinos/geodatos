---
type: "Dataset"
title: "layer_macroregiones1_4hezj"
description: "Capa vectorial infocapa:layer_macroregiones1_4hezj de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones1_4hezj"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_macroregiones1_4hezj)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones1_4hezj/metadata.json"
    title: "Metadatos de infocapa:layer_macroregiones1_4hezj en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones1_4hezj/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_macroregiones1_4hezj"
    alt_label:
      - "infocapa:layer_macroregiones1_4hezj"
      - "geodatosbolivia_minplanifica_infocapa_layer_macroregiones1_4hezj"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones1_4hezj/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9833631
      sha256: "7196a3cadeae8b4948c7adb8679da77d429841ffbf4bc72637feef7d66a9887d"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones1_4hezj/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44153169
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones1_4hezj/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2003619
      sha256: "ee1e0e8f3324c3b889db6c5c0b22f6e9cffe8d86e104cdcdb99b0996cccd3bb5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones1_4hezj/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones1_4hezj/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones1_4hezj/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_macroregiones1_4hezj

Capa vectorial infocapa:layer_macroregiones1_4hezj de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_macroregiones1_4hezj`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_macroregiones1_4hezj`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones1_4hezj)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1778
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones1_4hezj/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_macroregiones1_4hezj) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones1_4hezj`).
[^metadata]: Metadatos de infocapa:layer_macroregiones1_4hezj en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones1_4hezj/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones1_4hezj/datapackage.json`).
