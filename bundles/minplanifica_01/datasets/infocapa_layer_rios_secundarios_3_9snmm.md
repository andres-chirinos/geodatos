---
type: "Dataset"
title: "layer_rios_secundarios_3_9snmm"
description: "Capa vectorial infocapa:layer_rios_secundarios_3_9snmm de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_3_9snmm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_3_9snmm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_3_9snmm/metadata.json"
    title: "Metadatos de infocapa:layer_rios_secundarios_3_9snmm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_3_9snmm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_rios_secundarios_3_9snmm"
    alt_label:
      - "infocapa:layer_rios_secundarios_3_9snmm"
      - "geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_3_9snmm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_3_9snmm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6865484
      sha256: "df1776c5cb851216cbec9a12aaedfd75af4fd0b1855049b9d714ea12650bb722"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_3_9snmm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24099530
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_3_9snmm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2309385
      sha256: "88eeb6b26112332c90104e2a05be6c00aedb14dc28caf06f1f924ee09a088625"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_3_9snmm/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_3_9snmm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_3_9snmm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.639169, -22.893175, -57.570952, -9.767776]
---

# layer_rios_secundarios_3_9snmm

Capa vectorial infocapa:layer_rios_secundarios_3_9snmm de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_rios_secundarios_3_9snmm`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_3_9snmm`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_3_9snmm)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32455
- **Extensión WGS84:** `[-69.639169, -22.893175, -57.570952, -9.767776]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_3_9snmm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_3_9snmm) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_3_9snmm`).
[^metadata]: Metadatos de infocapa:layer_rios_secundarios_3_9snmm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_3_9snmm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_3_9snmm/datapackage.json`).
