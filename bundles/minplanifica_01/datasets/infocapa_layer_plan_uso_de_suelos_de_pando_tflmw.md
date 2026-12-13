---
type: "Dataset"
title: "layer_plan_uso_de_suelos_de_pando_tflmw"
description: "Capa vectorial infocapa:layer_plan_uso_de_suelos_de_pando_tflmw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_de_pando_tflmw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_de_pando_tflmw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_de_pando_tflmw/metadata.json"
    title: "Metadatos de infocapa:layer_plan_uso_de_suelos_de_pando_tflmw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_de_pando_tflmw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_uso_de_suelos_de_pando_tflmw"
    alt_label:
      - "infocapa:layer_plan_uso_de_suelos_de_pando_tflmw"
      - "geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_de_pando_tflmw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_de_pando_tflmw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 799660
      sha256: "53654bae95bc3c087189a05b773ca86742f3f791bb7b24af10334f0f236af11d"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_de_pando_tflmw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2514903
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_de_pando_tflmw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 340454
      sha256: "aa54f17df7e309a736aa4198b51178832f9c7ce507a5f6c9dfec76d01c78a883"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_de_pando_tflmw/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_de_pando_tflmw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_de_pando_tflmw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.562865, -12.502481, -65.28681, -9.677041]
---

# layer_plan_uso_de_suelos_de_pando_tflmw

Capa vectorial infocapa:layer_plan_uso_de_suelos_de_pando_tflmw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_plan_uso_de_suelos_de_pando_tflmw`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_de_pando_tflmw`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_de_pando_tflmw)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 212
- **Extensión WGS84:** `[-69.562865, -12.502481, -65.28681, -9.677041]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_de_pando_tflmw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_de_pando_tflmw) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_de_pando_tflmw`).
[^metadata]: Metadatos de infocapa:layer_plan_uso_de_suelos_de_pando_tflmw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_de_pando_tflmw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_de_pando_tflmw/datapackage.json`).
