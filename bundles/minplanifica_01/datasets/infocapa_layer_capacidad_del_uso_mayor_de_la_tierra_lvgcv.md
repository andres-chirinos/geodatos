---
type: "Dataset"
title: "layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv"
description: "Capa vectorial infocapa:layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv/metadata.json"
    title: "Metadatos de infocapa:layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv"
    alt_label:
      - "infocapa:layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv"
      - "geodatosbolivia_minplanifica_infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12834570
      sha256: "2ca83b026ba04220cfd4837863df2cb0a67496e5332889e15b8d8509e5c72290"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45171671
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3686670
      sha256: "a1fec6267f332e05ef07545b2da59c39301c083e2cc4df6ee1bc0a7ba81b0b95"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.457901, -9.677038]
---

# layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv

Capa vectorial infocapa:layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2391
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.457901, -9.677038]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv`).
[^metadata]: Metadatos de infocapa:layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capacidad_del_uso_mayor_de_la_tierra_lvgcv/datapackage.json`).
