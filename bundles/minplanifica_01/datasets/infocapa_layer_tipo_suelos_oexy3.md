---
type: "Dataset"
title: "layer_tipo_suelos_oexy3"
description: "Capa vectorial infocapa:layer_tipo_suelos_oexy3 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tipo_suelos_oexy3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_tipo_suelos_oexy3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tipo_suelos_oexy3/metadata.json"
    title: "Metadatos de infocapa:layer_tipo_suelos_oexy3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tipo_suelos_oexy3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_tipo_suelos_oexy3"
    alt_label:
      - "infocapa:layer_tipo_suelos_oexy3"
      - "geodatosbolivia_minplanifica_infocapa_layer_tipo_suelos_oexy3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tipo_suelos_oexy3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28667
      sha256: "4a79bb506d6254cc0d14d06409b29f86ccad4f8d0d5d939041e1b64669a1dd2f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tipo_suelos_oexy3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 81984
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tipo_suelos_oexy3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60219
      sha256: "a42b62d0b31d0d2eca9f12a6987e668974a47fc156e405e549e13b599a3e96b8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tipo_suelos_oexy3/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tipo_suelos_oexy3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tipo_suelos_oexy3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.280703, -17.53119, -66.06952, -17.257306]
---

# layer_tipo_suelos_oexy3

Capa vectorial infocapa:layer_tipo_suelos_oexy3 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_tipo_suelos_oexy3`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_tipo_suelos_oexy3`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tipo_suelos_oexy3)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-66.280703, -17.53119, -66.06952, -17.257306]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tipo_suelos_oexy3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_tipo_suelos_oexy3) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tipo_suelos_oexy3`).
[^metadata]: Metadatos de infocapa:layer_tipo_suelos_oexy3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tipo_suelos_oexy3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tipo_suelos_oexy3/datapackage.json`).
