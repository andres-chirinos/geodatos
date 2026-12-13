---
type: "Dataset"
title: "layer_tasa_de_dependencia_economica_w24ag"
description: "Capa vectorial infocapa:layer_tasa_de_dependencia_economica_w24ag de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tasa_de_dependencia_economica_w24ag"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_tasa_de_dependencia_economica_w24ag)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tasa_de_dependencia_economica_w24ag/metadata.json"
    title: "Metadatos de infocapa:layer_tasa_de_dependencia_economica_w24ag en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tasa_de_dependencia_economica_w24ag/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_tasa_de_dependencia_economica_w24ag"
    alt_label:
      - "infocapa:layer_tasa_de_dependencia_economica_w24ag"
      - "geodatosbolivia_minplanifica_infocapa_layer_tasa_de_dependencia_economica_w24ag"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tasa_de_dependencia_economica_w24ag/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 869053
      sha256: "2dccacd601dda9bfd6be57e6db25e41456362b56c842b07d5a7cadb80bb9180f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tasa_de_dependencia_economica_w24ag/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2496822
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tasa_de_dependencia_economica_w24ag/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 280679
      sha256: "44811bfa4dc3464f9ecfde40d73a767004af210d2e8278086e88639e742ef778"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tasa_de_dependencia_economica_w24ag/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tasa_de_dependencia_economica_w24ag/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tasa_de_dependencia_economica_w24ag/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.291933, -17.391312, -63.214621, -17.29115]
---

# layer_tasa_de_dependencia_economica_w24ag

Capa vectorial infocapa:layer_tasa_de_dependencia_economica_w24ag de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_tasa_de_dependencia_economica_w24ag`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_tasa_de_dependencia_economica_w24ag`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tasa_de_dependencia_economica_w24ag)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1940
- **Extensión WGS84:** `[-63.291933, -17.391312, -63.214621, -17.29115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tasa_de_dependencia_economica_w24ag/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_tasa_de_dependencia_economica_w24ag) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tasa_de_dependencia_economica_w24ag`).
[^metadata]: Metadatos de infocapa:layer_tasa_de_dependencia_economica_w24ag en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tasa_de_dependencia_economica_w24ag/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tasa_de_dependencia_economica_w24ag/datapackage.json`).
