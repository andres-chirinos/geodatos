---
type: "Dataset"
title: "layer_geologia_71f06"
description: "Capa vectorial infocapa:layer_geologia_71f06 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geologia_71f06"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_geologia_71f06)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_71f06/metadata.json"
    title: "Metadatos de infocapa:layer_geologia_71f06 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_71f06/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_geologia_71f06"
    alt_label:
      - "infocapa:layer_geologia_71f06"
      - "geodatosbolivia_minplanifica_infocapa_layer_geologia_71f06"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geologia_71f06/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10953612
      sha256: "4e2c6bf658d93bf235fbe852f66feef556c42c2c23d197ff4dab861f21d9b532"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geologia_71f06/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38335111
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geologia_71f06/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3876557
      sha256: "ceb094ded9895ceb670e7d43fafdf1e2d34e8640912c513d01a7775552981330"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_71f06/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_71f06/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_71f06/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.668958, -22.909704, -57.458124, -9.68802]
---

# layer_geologia_71f06

Capa vectorial infocapa:layer_geologia_71f06 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_geologia_71f06`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_geologia_71f06`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geologia_71f06)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1914
- **Extensión WGS84:** `[-69.668958, -22.909704, -57.458124, -9.68802]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_71f06/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_geologia_71f06) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geologia_71f06`).
[^metadata]: Metadatos de infocapa:layer_geologia_71f06 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_71f06/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_71f06/datapackage.json`).
