---
type: "Dataset"
title: "layer_balance_hidrico_ckf83"
description: "Capa vectorial infocapa:layer_balance_hidrico_ckf83 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_balance_hidrico_ckf83"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_balance_hidrico_ckf83)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_balance_hidrico_ckf83/metadata.json"
    title: "Metadatos de infocapa:layer_balance_hidrico_ckf83 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_balance_hidrico_ckf83/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_balance_hidrico_ckf83"
    alt_label:
      - "infocapa:layer_balance_hidrico_ckf83"
      - "geodatosbolivia_minplanifica_infocapa_layer_balance_hidrico_ckf83"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_balance_hidrico_ckf83/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21802122
      sha256: "51b1a65f84dc8212a4245d9005f83a8cd39b4f66ac5bf9f11be99985b2e8a7ac"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_balance_hidrico_ckf83/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 75348652
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_balance_hidrico_ckf83/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3543451
      sha256: "4fffb12f9b7cebe932caa7b3ff3a2ebe249569ac528e439317a59bb16f7ec937"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_balance_hidrico_ckf83/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_balance_hidrico_ckf83/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_balance_hidrico_ckf83/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644402, -22.898076, -57.454433, -9.671131]
---

# layer_balance_hidrico_ckf83

Capa vectorial infocapa:layer_balance_hidrico_ckf83 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_balance_hidrico_ckf83`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_balance_hidrico_ckf83`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_balance_hidrico_ckf83)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 744
- **Extensión WGS84:** `[-69.644402, -22.898076, -57.454433, -9.671131]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_balance_hidrico_ckf83/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_balance_hidrico_ckf83) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_balance_hidrico_ckf83`).
[^metadata]: Metadatos de infocapa:layer_balance_hidrico_ckf83 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_balance_hidrico_ckf83/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_balance_hidrico_ckf83/datapackage.json`).
