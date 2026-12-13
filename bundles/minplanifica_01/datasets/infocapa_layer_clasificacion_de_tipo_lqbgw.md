---
type: "Dataset"
title: "layer_clasificacion_de_tipo_lqbgw"
description: "Capa vectorial infocapa:layer_clasificacion_de_tipo_lqbgw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_clasificacion_de_tipo_lqbgw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_clasificacion_de_tipo_lqbgw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_clasificacion_de_tipo_lqbgw/metadata.json"
    title: "Metadatos de infocapa:layer_clasificacion_de_tipo_lqbgw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_clasificacion_de_tipo_lqbgw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_clasificacion_de_tipo_lqbgw"
    alt_label:
      - "infocapa:layer_clasificacion_de_tipo_lqbgw"
      - "geodatosbolivia_minplanifica_infocapa_layer_clasificacion_de_tipo_lqbgw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_clasificacion_de_tipo_lqbgw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14818
      sha256: "dcdc8a46e6f41bb046ee1a8e9723ca00995b5b4371bf8f51e73298b879c2f326"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_clasificacion_de_tipo_lqbgw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29066
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_clasificacion_de_tipo_lqbgw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40583
      sha256: "82492394902545f9a7477122e2134ee52fdcc6083f7390bdae64c51654ad4ba6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_clasificacion_de_tipo_lqbgw/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_clasificacion_de_tipo_lqbgw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_clasificacion_de_tipo_lqbgw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.241786, -63.2929, -19.860009]
---

# layer_clasificacion_de_tipo_lqbgw

Capa vectorial infocapa:layer_clasificacion_de_tipo_lqbgw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_clasificacion_de_tipo_lqbgw`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_clasificacion_de_tipo_lqbgw`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_clasificacion_de_tipo_lqbgw)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-63.698162, -20.241786, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_clasificacion_de_tipo_lqbgw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_clasificacion_de_tipo_lqbgw) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_clasificacion_de_tipo_lqbgw`).
[^metadata]: Metadatos de infocapa:layer_clasificacion_de_tipo_lqbgw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_clasificacion_de_tipo_lqbgw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_clasificacion_de_tipo_lqbgw/datapackage.json`).
