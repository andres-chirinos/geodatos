---
type: "Dataset"
title: "layer_tierra_de_produccion_forestal_permanente_pm7zz"
description: "Capa vectorial infocapa:layer_tierra_de_produccion_forestal_permanente_pm7zz de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz/metadata.json"
    title: "Metadatos de infocapa:layer_tierra_de_produccion_forestal_permanente_pm7zz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_tierra_de_produccion_forestal_permanente_pm7zz"
    alt_label:
      - "infocapa:layer_tierra_de_produccion_forestal_permanente_pm7zz"
      - "geodatosbolivia_minplanifica_infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3080400
      sha256: "12f34f57ce29190fe219d63fc023a0014e8341e6bc9bc1082cf941ac964f6414"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9065849
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 748761
      sha256: "a1fdec32414acabc0d9a14410b82ca63dc68ebe86acb9c2278bbaaf012450f8d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.500962, -22.707246, -57.453305, -9.671207]
---

# layer_tierra_de_produccion_forestal_permanente_pm7zz

Capa vectorial infocapa:layer_tierra_de_produccion_forestal_permanente_pm7zz de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_tierra_de_produccion_forestal_permanente_pm7zz`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 379
- **Extensión WGS84:** `[-69.500962, -22.707246, -57.453305, -9.671207]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz`).
[^metadata]: Metadatos de infocapa:layer_tierra_de_produccion_forestal_permanente_pm7zz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tierra_de_produccion_forestal_permanente_pm7zz/datapackage.json`).
