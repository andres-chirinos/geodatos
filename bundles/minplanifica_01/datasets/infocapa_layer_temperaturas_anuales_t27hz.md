---
type: "Dataset"
title: "layer_temperaturas_anuales_t27hz"
description: "Capa vectorial infocapa:layer_temperaturas_anuales_t27hz de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_temperaturas_anuales_t27hz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_temperaturas_anuales_t27hz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_temperaturas_anuales_t27hz/metadata.json"
    title: "Metadatos de infocapa:layer_temperaturas_anuales_t27hz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_temperaturas_anuales_t27hz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_temperaturas_anuales_t27hz"
    alt_label:
      - "infocapa:layer_temperaturas_anuales_t27hz"
      - "geodatosbolivia_minplanifica_infocapa_layer_temperaturas_anuales_t27hz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_temperaturas_anuales_t27hz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3998221
      sha256: "df3ab078625c3e69d38a0d000bcbceeb87958bb96653e41e19fcdd15b65f6c19"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_temperaturas_anuales_t27hz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11218777
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_temperaturas_anuales_t27hz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 443841
      sha256: "52edb0efb416e1096c45f42142adebc8e51aaaffeaf44f33cb132061d5ff8292"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_temperaturas_anuales_t27hz/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_temperaturas_anuales_t27hz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_temperaturas_anuales_t27hz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643817, -22.903328, -57.489674, -9.697285]
---

# layer_temperaturas_anuales_t27hz

Capa vectorial infocapa:layer_temperaturas_anuales_t27hz de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_temperaturas_anuales_t27hz`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_temperaturas_anuales_t27hz`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_temperaturas_anuales_t27hz)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 130
- **Extensión WGS84:** `[-69.643817, -22.903328, -57.489674, -9.697285]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_temperaturas_anuales_t27hz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_temperaturas_anuales_t27hz) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_temperaturas_anuales_t27hz`).
[^metadata]: Metadatos de infocapa:layer_temperaturas_anuales_t27hz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_temperaturas_anuales_t27hz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_temperaturas_anuales_t27hz/datapackage.json`).
