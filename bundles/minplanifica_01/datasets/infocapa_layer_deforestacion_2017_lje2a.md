---
type: "Dataset"
title: "layer_deforestacion_2017_lje2a"
description: "Capa vectorial infocapa:layer_deforestacion_2017_lje2a de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_lje2a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_lje2a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_lje2a/metadata.json"
    title: "Metadatos de infocapa:layer_deforestacion_2017_lje2a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_lje2a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_deforestacion_2017_lje2a"
    alt_label:
      - "infocapa:layer_deforestacion_2017_lje2a"
      - "geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_lje2a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_lje2a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9022054
      sha256: "dabe0300ed8a4e129523e665d80317b695900fdc1c70fe29a4b435218e6473c6"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_lje2a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 96722048
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_lje2a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5647419
      sha256: "9b5f2a30e787f72c76be54d1240c33387b7e5057c3f39e72c41b5b550eb6fb71"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_lje2a/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_lje2a/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_lje2a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.548468, -22.867963, -57.564043, -9.694529]
---

# layer_deforestacion_2017_lje2a

Capa vectorial infocapa:layer_deforestacion_2017_lje2a de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_deforestacion_2017_lje2a`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_lje2a`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_lje2a)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 137129
- **Extensión WGS84:** `[-69.548468, -22.867963, -57.564043, -9.694529]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_lje2a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_lje2a) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_lje2a`).
[^metadata]: Metadatos de infocapa:layer_deforestacion_2017_lje2a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_lje2a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_lje2a/datapackage.json`).
