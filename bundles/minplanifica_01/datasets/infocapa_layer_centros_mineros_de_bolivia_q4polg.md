---
type: "Dataset"
title: "layer_centros_mineros_de_bolivia_q4polg"
description: "Capa vectorial infocapa:layer_centros_mineros_de_bolivia_q4polg de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_centros_mineros_de_bolivia_q4polg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_centros_mineros_de_bolivia_q4polg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_centros_mineros_de_bolivia_q4polg/metadata.json"
    title: "Metadatos de infocapa:layer_centros_mineros_de_bolivia_q4polg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_centros_mineros_de_bolivia_q4polg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_centros_mineros_de_bolivia_q4polg"
    alt_label:
      - "infocapa:layer_centros_mineros_de_bolivia_q4polg"
      - "geodatosbolivia_minplanifica_infocapa_layer_centros_mineros_de_bolivia_q4polg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_centros_mineros_de_bolivia_q4polg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8160
      sha256: "5de06e2de84a0926eb0a3bd561d1d97e38d92d3027b45546d07b7be4ff732104"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_centros_mineros_de_bolivia_q4polg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23458
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_centros_mineros_de_bolivia_q4polg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24491
      sha256: "b33d718b28745dc68ca8b847f62abd9b7cf3cc973e287cacedd3d7c730710d3b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_centros_mineros_de_bolivia_q4polg/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_centros_mineros_de_bolivia_q4polg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_centros_mineros_de_bolivia_q4polg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.540012, -22.46041, -57.822697, -9.949539]
---

# layer_centros_mineros_de_bolivia_q4polg

Capa vectorial infocapa:layer_centros_mineros_de_bolivia_q4polg de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_centros_mineros_de_bolivia_q4polg`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_centros_mineros_de_bolivia_q4polg`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_centros_mineros_de_bolivia_q4polg)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 77
- **Extensión WGS84:** `[-69.540012, -22.46041, -57.822697, -9.949539]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_centros_mineros_de_bolivia_q4polg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_centros_mineros_de_bolivia_q4polg) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_centros_mineros_de_bolivia_q4polg`).
[^metadata]: Metadatos de infocapa:layer_centros_mineros_de_bolivia_q4polg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_centros_mineros_de_bolivia_q4polg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_centros_mineros_de_bolivia_q4polg/datapackage.json`).
