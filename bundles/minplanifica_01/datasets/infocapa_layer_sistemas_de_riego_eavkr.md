---
type: "Dataset"
title: "layer_sistemas_de_riego_eavkr"
description: "Capa vectorial infocapa:layer_sistemas_de_riego_eavkr de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sistemas_de_riego_eavkr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sistemas_de_riego_eavkr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sistemas_de_riego_eavkr/metadata.json"
    title: "Metadatos de infocapa:layer_sistemas_de_riego_eavkr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sistemas_de_riego_eavkr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sistemas_de_riego_eavkr"
    alt_label:
      - "infocapa:layer_sistemas_de_riego_eavkr"
      - "geodatosbolivia_minplanifica_infocapa_layer_sistemas_de_riego_eavkr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sistemas_de_riego_eavkr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 217902
      sha256: "582b26ffe828e254d4c8a4f84000ba8b83f81becf464fad589efbae39fdcccdb"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sistemas_de_riego_eavkr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1807485
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sistemas_de_riego_eavkr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 156060
      sha256: "87e31bfcb1dee999cccd580335f297a7dd8281cfb87c1c5cf652d7c6648f5c5e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sistemas_de_riego_eavkr/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sistemas_de_riego_eavkr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sistemas_de_riego_eavkr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.45, -22.720278, -59.751411, -13.757064]
---

# layer_sistemas_de_riego_eavkr

Capa vectorial infocapa:layer_sistemas_de_riego_eavkr de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_sistemas_de_riego_eavkr`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_sistemas_de_riego_eavkr`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sistemas_de_riego_eavkr)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5817
- **Extensión WGS84:** `[-69.45, -22.720278, -59.751411, -13.757064]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sistemas_de_riego_eavkr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sistemas_de_riego_eavkr) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sistemas_de_riego_eavkr`).
[^metadata]: Metadatos de infocapa:layer_sistemas_de_riego_eavkr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sistemas_de_riego_eavkr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sistemas_de_riego_eavkr/datapackage.json`).
