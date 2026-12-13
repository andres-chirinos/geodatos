---
type: "Dataset"
title: "layer_unidades_educativas_f1iwe"
description: "Capa vectorial infocapa:layer_unidades_educativas_f1iwe de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_educativas_f1iwe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_unidades_educativas_f1iwe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_educativas_f1iwe/metadata.json"
    title: "Metadatos de infocapa:layer_unidades_educativas_f1iwe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_educativas_f1iwe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_unidades_educativas_f1iwe"
    alt_label:
      - "infocapa:layer_unidades_educativas_f1iwe"
      - "geodatosbolivia_minplanifica_infocapa_layer_unidades_educativas_f1iwe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_educativas_f1iwe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 668437
      sha256: "105dfdaf97253224c54ea2c323916e1e1c585ce337c406fd4d8e161fabf659e2"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_educativas_f1iwe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6452117
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_educativas_f1iwe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 308350
      sha256: "9601b11c2a89070bbd235a5ddffaaa4640e3a029722e76259d15614964473168"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_educativas_f1iwe/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_educativas_f1iwe/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_educativas_f1iwe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564774, -22.851732, -57.705265, -10.032903]
---

# layer_unidades_educativas_f1iwe

Capa vectorial infocapa:layer_unidades_educativas_f1iwe de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_unidades_educativas_f1iwe`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_unidades_educativas_f1iwe`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_educativas_f1iwe)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15986
- **Extensión WGS84:** `[-69.564774, -22.851732, -57.705265, -10.032903]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_educativas_f1iwe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_unidades_educativas_f1iwe) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_educativas_f1iwe`).
[^metadata]: Metadatos de infocapa:layer_unidades_educativas_f1iwe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_educativas_f1iwe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_educativas_f1iwe/datapackage.json`).
