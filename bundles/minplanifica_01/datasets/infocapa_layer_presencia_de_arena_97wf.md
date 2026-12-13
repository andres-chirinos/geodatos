---
type: "Dataset"
title: "layer_presencia_de_arena_97wf"
description: "Capa vectorial infocapa:layer_presencia_de_arena_97wf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_97wf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_97wf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_97wf/metadata.json"
    title: "Metadatos de infocapa:layer_presencia_de_arena_97wf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_97wf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_presencia_de_arena_97wf"
    alt_label:
      - "infocapa:layer_presencia_de_arena_97wf"
      - "geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_97wf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_97wf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10964609
      sha256: "ae5d3dd885e6602e797121164f6138f01824c232a7f353d0b65a530a589e2f76"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_97wf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40341803
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_97wf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6086846
      sha256: "6f38ec4171c29f5d8c370d052407af432271c0ba867e26a91528933e9ff2beee"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_97wf/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_97wf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_97wf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.639534, -22.904238, -57.454434, -9.673073]
---

# layer_presencia_de_arena_97wf

Capa vectorial infocapa:layer_presencia_de_arena_97wf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_presencia_de_arena_97wf`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_97wf`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_97wf)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1706
- **Extensión WGS84:** `[-69.639534, -22.904238, -57.454434, -9.673073]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_97wf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_97wf) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_97wf`).
[^metadata]: Metadatos de infocapa:layer_presencia_de_arena_97wf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_97wf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_97wf/datapackage.json`).
