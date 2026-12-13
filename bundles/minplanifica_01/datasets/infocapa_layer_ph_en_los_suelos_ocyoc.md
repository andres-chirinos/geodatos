---
type: "Dataset"
title: "layer_ph_en_los_suelos_ocyoc"
description: "Capa vectorial infocapa:layer_ph_en_los_suelos_ocyoc de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ocyoc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ocyoc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ocyoc/metadata.json"
    title: "Metadatos de infocapa:layer_ph_en_los_suelos_ocyoc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ocyoc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_ph_en_los_suelos_ocyoc"
    alt_label:
      - "infocapa:layer_ph_en_los_suelos_ocyoc"
      - "geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ocyoc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ocyoc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16676033
      sha256: "2eec8423b39af18c6386ca2152bb89a49906e7f06cbd71eed1b55ef27769a246"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ocyoc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 70256064
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ocyoc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7918109
      sha256: "df9b1d3d725d918565b994ec40a05461abf356518903fc8284cd3f339f35f7fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ocyoc/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ocyoc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ocyoc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644337, -22.8917, -57.454434, -9.6735]
---

# layer_ph_en_los_suelos_ocyoc

Capa vectorial infocapa:layer_ph_en_los_suelos_ocyoc de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_ph_en_los_suelos_ocyoc`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ocyoc`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ocyoc)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5603
- **Extensión WGS84:** `[-69.644337, -22.8917, -57.454434, -9.6735]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ocyoc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ocyoc) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ocyoc`).
[^metadata]: Metadatos de infocapa:layer_ph_en_los_suelos_ocyoc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ocyoc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ocyoc/datapackage.json`).
