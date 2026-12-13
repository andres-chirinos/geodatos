---
type: "Dataset"
title: "layer_estaciones_ferreas_jixexk"
description: "Capa vectorial infospie:layer_estaciones_ferreas_jixexk de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_estaciones_ferreas_jixexk"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_estaciones_ferreas_jixexk)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_ferreas_jixexk/metadata.json"
    title: "Metadatos de infospie:layer_estaciones_ferreas_jixexk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_ferreas_jixexk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_estaciones_ferreas_jixexk"
    alt_label:
      - "infospie:layer_estaciones_ferreas_jixexk"
      - "geodatosbolivia_minplanifica_infospie_layer_estaciones_ferreas_jixexk"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_estaciones_ferreas_jixexk/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2679
      sha256: "3c5c59dc2d66c71fc365e7a859acef9797359fb06782242acdae8d368479d861"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_estaciones_ferreas_jixexk/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2206
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_estaciones_ferreas_jixexk/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19492
      sha256: "c20d3a195abe2ec41c90e1ee0033e560adec972eab5d98b3159beba65941ff3f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_ferreas_jixexk/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_ferreas_jixexk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_ferreas_jixexk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.109876, -22.083207, -57.714439, -17.792882]
---

# layer_estaciones_ferreas_jixexk

Capa vectorial infospie:layer_estaciones_ferreas_jixexk de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_estaciones_ferreas_jixexk`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_estaciones_ferreas_jixexk`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_estaciones_ferreas_jixexk)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-67.109876, -22.083207, -57.714439, -17.792882]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_ferreas_jixexk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_estaciones_ferreas_jixexk) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_estaciones_ferreas_jixexk`).
[^metadata]: Metadatos de infospie:layer_estaciones_ferreas_jixexk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_ferreas_jixexk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_estaciones_ferreas_jixexk/datapackage.json`).
