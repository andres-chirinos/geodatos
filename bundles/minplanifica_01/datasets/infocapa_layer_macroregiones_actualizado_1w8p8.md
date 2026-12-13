---
type: "Dataset"
title: "layer_macroregiones_actualizado_1w8p8"
description: "Capa vectorial infocapa:layer_macroregiones_actualizado_1w8p8 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_1w8p8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_1w8p8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_1w8p8/metadata.json"
    title: "Metadatos de infocapa:layer_macroregiones_actualizado_1w8p8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_1w8p8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_macroregiones_actualizado_1w8p8"
    alt_label:
      - "infocapa:layer_macroregiones_actualizado_1w8p8"
      - "geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_1w8p8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_1w8p8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8250715
      sha256: "36497df238ee84cbd1a39304e7a07b3543dcf99bc4bcdd4db4865ba9e6191cbd"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_1w8p8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27723266
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_1w8p8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1991714
      sha256: "fd4d04a93fa2b3cbcebf62b70e2ee664f48c504e2ac0797230737b78bde31884"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_1w8p8/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_1w8p8/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_1w8p8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_macroregiones_actualizado_1w8p8

Capa vectorial infocapa:layer_macroregiones_actualizado_1w8p8 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_macroregiones_actualizado_1w8p8`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_1w8p8`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_1w8p8)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_1w8p8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_1w8p8) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_1w8p8`).
[^metadata]: Metadatos de infocapa:layer_macroregiones_actualizado_1w8p8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_1w8p8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_1w8p8/datapackage.json`).
