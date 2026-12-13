---
type: "Dataset"
title: "layer_caudal_especifico_fjvwf"
description: "Capa vectorial infocapa:layer_caudal_especifico_fjvwf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_caudal_especifico_fjvwf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_caudal_especifico_fjvwf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudal_especifico_fjvwf/metadata.json"
    title: "Metadatos de infocapa:layer_caudal_especifico_fjvwf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudal_especifico_fjvwf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_caudal_especifico_fjvwf"
    alt_label:
      - "infocapa:layer_caudal_especifico_fjvwf"
      - "geodatosbolivia_minplanifica_infocapa_layer_caudal_especifico_fjvwf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_caudal_especifico_fjvwf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18531661
      sha256: "97d91923f862effff9a8e1b9e75302df5b1767e3281fcd4abb6249e611e9361d"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_caudal_especifico_fjvwf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58437884
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_caudal_especifico_fjvwf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2298979
      sha256: "e31df47c797a88ef9159673ef285fde31a9decbe274498f6ad4bdedb251cd97f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudal_especifico_fjvwf/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudal_especifico_fjvwf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudal_especifico_fjvwf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# layer_caudal_especifico_fjvwf

Capa vectorial infocapa:layer_caudal_especifico_fjvwf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_caudal_especifico_fjvwf`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_caudal_especifico_fjvwf`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_caudal_especifico_fjvwf)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudal_especifico_fjvwf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_caudal_especifico_fjvwf) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_caudal_especifico_fjvwf`).
[^metadata]: Metadatos de infocapa:layer_caudal_especifico_fjvwf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudal_especifico_fjvwf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudal_especifico_fjvwf/datapackage.json`).
