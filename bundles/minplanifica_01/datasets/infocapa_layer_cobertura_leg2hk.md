---
type: "Dataset"
title: "layer_cobertura_leg2hk"
description: "Capa vectorial infocapa:layer_cobertura_leg2hk de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cobertura_leg2hk"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cobertura_leg2hk)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_leg2hk/metadata.json"
    title: "Metadatos de infocapa:layer_cobertura_leg2hk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_leg2hk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_cobertura_leg2hk"
    alt_label:
      - "infocapa:layer_cobertura_leg2hk"
      - "geodatosbolivia_minplanifica_infocapa_layer_cobertura_leg2hk"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cobertura_leg2hk/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1273117
      sha256: "332a20d80c31f0b2489fcf01a53a9f5419c72c153bc1aa8dd036c256c97794d7"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cobertura_leg2hk/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7188707
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cobertura_leg2hk/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 477425
      sha256: "a3eb0a7ee9c37757fdc006e7a98049309453d5d082b9e1e48a75fa7d1d21b9dd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_leg2hk/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_leg2hk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_leg2hk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.834184]
---

# layer_cobertura_leg2hk

Capa vectorial infocapa:layer_cobertura_leg2hk de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_cobertura_leg2hk`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_cobertura_leg2hk`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cobertura_leg2hk)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19419
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.834184]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_leg2hk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cobertura_leg2hk) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cobertura_leg2hk`).
[^metadata]: Metadatos de infocapa:layer_cobertura_leg2hk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_leg2hk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_leg2hk/datapackage.json`).
