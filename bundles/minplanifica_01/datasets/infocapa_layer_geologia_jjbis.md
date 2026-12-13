---
type: "Dataset"
title: "layer_geologia_jjbis"
description: "Capa vectorial infocapa:layer_geologia_jjbis de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geologia_jjbis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_geologia_jjbis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_jjbis/metadata.json"
    title: "Metadatos de infocapa:layer_geologia_jjbis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_jjbis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_geologia_jjbis"
    alt_label:
      - "infocapa:layer_geologia_jjbis"
      - "geodatosbolivia_minplanifica_infocapa_layer_geologia_jjbis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geologia_jjbis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10963932
      sha256: "7c453503b4d53d08e77e1da3745da0edbd2ae6160421b9389475c02bcaa3245f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geologia_jjbis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38352559
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geologia_jjbis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3878206
      sha256: "daaa68dff79b160cf7a2ac038c40130e9d9ce84700b5fc0c7512e4854a5caac9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_jjbis/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_jjbis/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_jjbis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.668958, -22.909704, -57.458124, -9.68802]
---

# layer_geologia_jjbis

Capa vectorial infocapa:layer_geologia_jjbis de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_geologia_jjbis`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_geologia_jjbis`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geologia_jjbis)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1914
- **Extensión WGS84:** `[-69.668958, -22.909704, -57.458124, -9.68802]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_jjbis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_geologia_jjbis) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geologia_jjbis`).
[^metadata]: Metadatos de infocapa:layer_geologia_jjbis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_jjbis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_jjbis/datapackage.json`).
