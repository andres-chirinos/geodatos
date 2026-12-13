---
type: "Dataset"
title: "layer_plan_general_de_manejo_forestal_bbduz"
description: "Capa vectorial infocapa:layer_plan_general_de_manejo_forestal_bbduz de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_general_de_manejo_forestal_bbduz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_general_de_manejo_forestal_bbduz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_general_de_manejo_forestal_bbduz/metadata.json"
    title: "Metadatos de infocapa:layer_plan_general_de_manejo_forestal_bbduz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_general_de_manejo_forestal_bbduz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_general_de_manejo_forestal_bbduz"
    alt_label:
      - "infocapa:layer_plan_general_de_manejo_forestal_bbduz"
      - "geodatosbolivia_minplanifica_infocapa_layer_plan_general_de_manejo_forestal_bbduz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_general_de_manejo_forestal_bbduz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3191698
      sha256: "ebd754ae4d5199aa40a24600005de5e2cc6a9a072c4180b0909ac8cf1100d590"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_general_de_manejo_forestal_bbduz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10316415
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_general_de_manejo_forestal_bbduz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 944167
      sha256: "e0fc4028257c67d8284b221049b4e1f6a6e7efb1cf12bcb9f7788a6500eeed49"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_general_de_manejo_forestal_bbduz/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_general_de_manejo_forestal_bbduz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_general_de_manejo_forestal_bbduz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567822, -22.347644, -57.55972, -9.836915]
---

# layer_plan_general_de_manejo_forestal_bbduz

Capa vectorial infocapa:layer_plan_general_de_manejo_forestal_bbduz de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_plan_general_de_manejo_forestal_bbduz`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_plan_general_de_manejo_forestal_bbduz`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_general_de_manejo_forestal_bbduz)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6686
- **Extensión WGS84:** `[-69.567822, -22.347644, -57.55972, -9.836915]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_general_de_manejo_forestal_bbduz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_general_de_manejo_forestal_bbduz) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_general_de_manejo_forestal_bbduz`).
[^metadata]: Metadatos de infocapa:layer_plan_general_de_manejo_forestal_bbduz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_general_de_manejo_forestal_bbduz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_general_de_manejo_forestal_bbduz/datapackage.json`).
