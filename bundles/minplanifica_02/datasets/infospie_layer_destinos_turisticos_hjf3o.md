---
type: "Dataset"
title: "layer_destinos_turisticos_hjf3o"
description: "Capa vectorial infospie:layer_destinos_turisticos_hjf3o de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_destinos_turisticos_hjf3o"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_destinos_turisticos_hjf3o)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_destinos_turisticos_hjf3o/metadata.json"
    title: "Metadatos de infospie:layer_destinos_turisticos_hjf3o en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_destinos_turisticos_hjf3o/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_destinos_turisticos_hjf3o"
    alt_label:
      - "infospie:layer_destinos_turisticos_hjf3o"
      - "geodatosbolivia_minplanifica_infospie_layer_destinos_turisticos_hjf3o"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_destinos_turisticos_hjf3o/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9167
      sha256: "a6115e98babae3b4fb291e1ab7f739ae094247f5cad25b38308c9caa45acfcfb"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_destinos_turisticos_hjf3o/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27251
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_destinos_turisticos_hjf3o/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22695
      sha256: "e466f1e6077c5c01a2b7a0718ca4ef3c592f34d93ed0cc1a302f4e9c09221868"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_destinos_turisticos_hjf3o/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_destinos_turisticos_hjf3o/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_destinos_turisticos_hjf3o/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.173069, -22.828244, -59.191363, -11.0098]
---

# layer_destinos_turisticos_hjf3o

Capa vectorial infospie:layer_destinos_turisticos_hjf3o de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_destinos_turisticos_hjf3o`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_destinos_turisticos_hjf3o`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_destinos_turisticos_hjf3o)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 107
- **Extensión WGS84:** `[-69.173069, -22.828244, -59.191363, -11.0098]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_destinos_turisticos_hjf3o/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_destinos_turisticos_hjf3o) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_destinos_turisticos_hjf3o`).
[^metadata]: Metadatos de infospie:layer_destinos_turisticos_hjf3o en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_destinos_turisticos_hjf3o/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_destinos_turisticos_hjf3o/datapackage.json`).
