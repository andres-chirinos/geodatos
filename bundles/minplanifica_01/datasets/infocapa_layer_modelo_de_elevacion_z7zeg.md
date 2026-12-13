---
type: "Dataset"
title: "layer_modelo_de_elevacion_z7zeg"
description: "Capa vectorial infocapa:layer_modelo_de_elevacion_z7zeg de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_z7zeg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_z7zeg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_z7zeg/metadata.json"
    title: "Metadatos de infocapa:layer_modelo_de_elevacion_z7zeg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_z7zeg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_modelo_de_elevacion_z7zeg"
    alt_label:
      - "infocapa:layer_modelo_de_elevacion_z7zeg"
      - "geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_z7zeg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_z7zeg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19108459
      sha256: "d0ce6743cc64e7035998dc1fd4c39cee02cc294f15344935503fb9c679c86e49"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_z7zeg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 67918714
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_z7zeg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7778325
      sha256: "2d3db2233146fedefc25efb9308c43dfee744ad4c423c420042a2fcf85d61236"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_z7zeg/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_z7zeg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_z7zeg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644574, -22.905507, -57.454508, -9.670546]
---

# layer_modelo_de_elevacion_z7zeg

Capa vectorial infocapa:layer_modelo_de_elevacion_z7zeg de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_modelo_de_elevacion_z7zeg`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_z7zeg`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_z7zeg)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1230
- **Extensión WGS84:** `[-69.644574, -22.905507, -57.454508, -9.670546]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_z7zeg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_z7zeg) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_z7zeg`).
[^metadata]: Metadatos de infocapa:layer_modelo_de_elevacion_z7zeg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_z7zeg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_z7zeg/datapackage.json`).
