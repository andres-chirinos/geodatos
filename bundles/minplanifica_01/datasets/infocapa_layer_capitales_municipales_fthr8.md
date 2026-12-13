---
type: "Dataset"
title: "layer_capitales_municipales_fthr8"
description: "Capa vectorial infocapa:layer_capitales_municipales_fthr8 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_fthr8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_fthr8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_fthr8/metadata.json"
    title: "Metadatos de infocapa:layer_capitales_municipales_fthr8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_fthr8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_capitales_municipales_fthr8"
    alt_label:
      - "infocapa:layer_capitales_municipales_fthr8"
      - "geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_fthr8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_fthr8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23685
      sha256: "70ff73427e81bc61b90b79fdf579b129f1cd67fd8749b1d13c5efe5004918928"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_fthr8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 87906
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_fthr8/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_fthr8/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_fthr8/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_fthr8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567313, -22.733069, -57.716281, -10.0592]
---

# layer_capitales_municipales_fthr8

Capa vectorial infocapa:layer_capitales_municipales_fthr8 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_capitales_municipales_fthr8`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_fthr8`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_fthr8)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.567313, -22.733069, -57.716281, -10.0592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_fthr8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_fthr8) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_capitales_municipales_fthr8`).
[^metadata]: Metadatos de infocapa:layer_capitales_municipales_fthr8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_fthr8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_capitales_municipales_fthr8/datapackage.json`).
