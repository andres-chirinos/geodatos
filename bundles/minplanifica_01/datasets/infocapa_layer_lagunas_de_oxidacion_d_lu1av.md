---
type: "Dataset"
title: "layer_lagunas_de_oxidacion_d_lu1av"
description: "Capa vectorial infocapa:layer_lagunas_de_oxidacion_d_lu1av de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_lagunas_de_oxidacion_d_lu1av"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_lagunas_de_oxidacion_d_lu1av)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_lagunas_de_oxidacion_d_lu1av/metadata.json"
    title: "Metadatos de infocapa:layer_lagunas_de_oxidacion_d_lu1av en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_lagunas_de_oxidacion_d_lu1av/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_lagunas_de_oxidacion_d_lu1av"
    alt_label:
      - "infocapa:layer_lagunas_de_oxidacion_d_lu1av"
      - "geodatosbolivia_minplanifica_infocapa_layer_lagunas_de_oxidacion_d_lu1av"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_lagunas_de_oxidacion_d_lu1av/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3704
      sha256: "a0ee5ca4169a5d8b3c415cd528e5eda240e4359108dcac84a41f9e2f5c35f4aa"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_lagunas_de_oxidacion_d_lu1av/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3840
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_lagunas_de_oxidacion_d_lu1av/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17613
      sha256: "0dd44084c23ad4df677f9c869cac9671e62e869c7ca1ed1e0221d6bba2363800"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_lagunas_de_oxidacion_d_lu1av/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_lagunas_de_oxidacion_d_lu1av/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_lagunas_de_oxidacion_d_lu1av/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.274141, -17.297823, -63.25602, -17.273729]
---

# layer_lagunas_de_oxidacion_d_lu1av

Capa vectorial infocapa:layer_lagunas_de_oxidacion_d_lu1av de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_lagunas_de_oxidacion_d_lu1av`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_lagunas_de_oxidacion_d_lu1av`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_lagunas_de_oxidacion_d_lu1av)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-63.274141, -17.297823, -63.25602, -17.273729]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_lagunas_de_oxidacion_d_lu1av/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_lagunas_de_oxidacion_d_lu1av) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_lagunas_de_oxidacion_d_lu1av`).
[^metadata]: Metadatos de infocapa:layer_lagunas_de_oxidacion_d_lu1av en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_lagunas_de_oxidacion_d_lu1av/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_lagunas_de_oxidacion_d_lu1av/datapackage.json`).
