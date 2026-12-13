---
type: "Dataset"
title: "layer_establecimientos_de_hospedaje_atgcu"
description: "Capa vectorial infocapa:layer_establecimientos_de_hospedaje_atgcu de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_hospedaje_atgcu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_hospedaje_atgcu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_hospedaje_atgcu/metadata.json"
    title: "Metadatos de infocapa:layer_establecimientos_de_hospedaje_atgcu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_hospedaje_atgcu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_establecimientos_de_hospedaje_atgcu"
    alt_label:
      - "infocapa:layer_establecimientos_de_hospedaje_atgcu"
      - "geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_hospedaje_atgcu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_hospedaje_atgcu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 100869
      sha256: "67ea5f6616f7ae123399682ec5348ac893ea929cbbc1447808265a9bbc6f2b48"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_hospedaje_atgcu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 637517
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_hospedaje_atgcu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35060
      sha256: "a61a08a5a41c5bf372ec5f49f97dfacbc895c75dd5d15592a03a9dc64dee82d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_hospedaje_atgcu/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_hospedaje_atgcu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_hospedaje_atgcu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.098618, -22.207996, -57.734903, -10.80924]
---

# layer_establecimientos_de_hospedaje_atgcu

Capa vectorial infocapa:layer_establecimientos_de_hospedaje_atgcu de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_establecimientos_de_hospedaje_atgcu`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_hospedaje_atgcu`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_hospedaje_atgcu)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1618
- **Extensión WGS84:** `[-69.098618, -22.207996, -57.734903, -10.80924]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_hospedaje_atgcu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_hospedaje_atgcu) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_hospedaje_atgcu`).
[^metadata]: Metadatos de infocapa:layer_establecimientos_de_hospedaje_atgcu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_hospedaje_atgcu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_hospedaje_atgcu/datapackage.json`).
