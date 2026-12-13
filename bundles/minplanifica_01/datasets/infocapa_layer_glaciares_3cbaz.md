---
type: "Dataset"
title: "layer_glaciares_3cbaz"
description: "Capa vectorial infocapa:layer_glaciares_3cbaz de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_glaciares_3cbaz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_glaciares_3cbaz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_3cbaz/metadata.json"
    title: "Metadatos de infocapa:layer_glaciares_3cbaz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_3cbaz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_glaciares_3cbaz"
    alt_label:
      - "infocapa:layer_glaciares_3cbaz"
      - "geodatosbolivia_minplanifica_infocapa_layer_glaciares_3cbaz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_glaciares_3cbaz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 100966
      sha256: "1c9c01acaf7a1daac1754bd3cf6962d4bdeb0c61ddb8f2d28f281f6861fb711c"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_glaciares_3cbaz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 291758
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_glaciares_3cbaz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62719
      sha256: "916f8adb537287a6373e315ef27878b5a725e5d30d1c2616a1af339f3d583c71"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_3cbaz/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_3cbaz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_3cbaz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.173323, -16.686223, -67.730833, -16.264167]
---

# layer_glaciares_3cbaz

Capa vectorial infocapa:layer_glaciares_3cbaz de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_glaciares_3cbaz`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_glaciares_3cbaz`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_glaciares_3cbaz)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.173323, -16.686223, -67.730833, -16.264167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_3cbaz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_glaciares_3cbaz) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_glaciares_3cbaz`).
[^metadata]: Metadatos de infocapa:layer_glaciares_3cbaz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_3cbaz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_3cbaz/datapackage.json`).
