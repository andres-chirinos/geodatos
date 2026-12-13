---
type: "Dataset"
title: "layer_capitales_municipales_ki2h1"
description: "Capa vectorial infocapa:layer_capitales_municipales_ki2h1 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_ki2h1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_ki2h1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_ki2h1/metadata.json"
    title: "Metadatos de infocapa:layer_capitales_municipales_ki2h1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_ki2h1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_capitales_municipales_ki2h1"
    alt_label:
      - "infocapa:layer_capitales_municipales_ki2h1"
      - "geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_ki2h1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_ki2h1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23689
      sha256: "a25d8c3d2557c362e086ee80e857842940f228dc9e1de0e018beb6ed6d820cfd"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_ki2h1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 87906
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_ki2h1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30703
      sha256: "c372da0c03dc0698151ca3dab629b6c206b628d2f0afaa5eebcd901cdb7e40bc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_ki2h1/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_ki2h1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_ki2h1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567313, -22.733069, -57.716281, -10.0592]
---

# layer_capitales_municipales_ki2h1

Capa vectorial infocapa:layer_capitales_municipales_ki2h1 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_capitales_municipales_ki2h1`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_ki2h1`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_ki2h1)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.567313, -22.733069, -57.716281, -10.0592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_ki2h1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_ki2h1) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_ki2h1`).
[^metadata]: Metadatos de infocapa:layer_capitales_municipales_ki2h1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_ki2h1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_ki2h1/datapackage.json`).
