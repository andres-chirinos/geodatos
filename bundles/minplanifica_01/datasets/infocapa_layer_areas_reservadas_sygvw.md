---
type: "Dataset"
title: "layer_areas_reservadas_sygvw"
description: "Capa vectorial infocapa:layer_areas_reservadas_sygvw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_reservadas_sygvw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_reservadas_sygvw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_reservadas_sygvw/metadata.json"
    title: "Metadatos de infocapa:layer_areas_reservadas_sygvw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_reservadas_sygvw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_reservadas_sygvw"
    alt_label:
      - "infocapa:layer_areas_reservadas_sygvw"
      - "geodatosbolivia_minplanifica_infocapa_layer_areas_reservadas_sygvw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_reservadas_sygvw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2533544
      sha256: "20a78eea90055a6883904df68c5b577579aee2f89800f3b3cc7662089264d5d1"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_reservadas_sygvw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10294234
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_reservadas_sygvw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 371384
      sha256: "f682efa4d712adc2f0f404bc2c1e1b07f624088187e5f6f6a818634f7818e7bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_reservadas_sygvw/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_reservadas_sygvw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_reservadas_sygvw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.528209, -22.694418, -57.901761, -10.719969]
---

# layer_areas_reservadas_sygvw

Capa vectorial infocapa:layer_areas_reservadas_sygvw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_areas_reservadas_sygvw`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_areas_reservadas_sygvw`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_reservadas_sygvw)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1075
- **Extensión WGS84:** `[-69.528209, -22.694418, -57.901761, -10.719969]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_reservadas_sygvw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_reservadas_sygvw) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_reservadas_sygvw`).
[^metadata]: Metadatos de infocapa:layer_areas_reservadas_sygvw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_reservadas_sygvw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_reservadas_sygvw/datapackage.json`).
