---
type: "Dataset"
title: "layer_macroregiones_kgyd"
description: "Capa vectorial infocapa:layer_macroregiones_kgyd de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_kgyd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_macroregiones_kgyd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_kgyd/metadata.json"
    title: "Metadatos de infocapa:layer_macroregiones_kgyd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_kgyd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_macroregiones_kgyd"
    alt_label:
      - "infocapa:layer_macroregiones_kgyd"
      - "geodatosbolivia_minplanifica_infocapa_layer_macroregiones_kgyd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_kgyd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9846756
      sha256: "9b79604189a61a94e9bfdfc00242f4fa0b36c5af51f70a998664fb13697a72d5"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_kgyd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44170366
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_kgyd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2022208
      sha256: "1f70bdceb98c9264dbfcebbc25eeb324c065885e14ade029ca5ee2f40a7b680d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_kgyd/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_kgyd/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_kgyd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_macroregiones_kgyd

Capa vectorial infocapa:layer_macroregiones_kgyd de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_macroregiones_kgyd`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_macroregiones_kgyd`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_kgyd)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1778
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_kgyd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_macroregiones_kgyd) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_kgyd`).
[^metadata]: Metadatos de infocapa:layer_macroregiones_kgyd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_kgyd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_kgyd/datapackage.json`).
