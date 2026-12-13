---
type: "Dataset"
title: "layer_plan_uso_de_suelos_santa_cruz_87oxd"
description: "Capa vectorial infocapa:layer_plan_uso_de_suelos_santa_cruz_87oxd de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd/metadata.json"
    title: "Metadatos de infocapa:layer_plan_uso_de_suelos_santa_cruz_87oxd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_uso_de_suelos_santa_cruz_87oxd"
    alt_label:
      - "infocapa:layer_plan_uso_de_suelos_santa_cruz_87oxd"
      - "geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 903083
      sha256: "371260db6921c2871a9866a86b419b9fb89c832f3efde54549c680eb7a617d5c"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2919284
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 383547
      sha256: "34962775d76581f7524add698cb698f6f70ba0b3561ae71234dfa38b206322b4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.841328, -20.468015, -57.452321, -13.492231]
---

# layer_plan_uso_de_suelos_santa_cruz_87oxd

Capa vectorial infocapa:layer_plan_uso_de_suelos_santa_cruz_87oxd de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_plan_uso_de_suelos_santa_cruz_87oxd`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 332
- **Extensión WGS84:** `[-64.841328, -20.468015, -57.452321, -13.492231]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd`).
[^metadata]: Metadatos de infocapa:layer_plan_uso_de_suelos_santa_cruz_87oxd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_santa_cruz_87oxd/datapackage.json`).
