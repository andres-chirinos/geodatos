---
type: "Dataset"
title: "layer_deforestacion_2017_nvfoh"
description: "Capa vectorial infocapa:layer_deforestacion_2017_nvfoh de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_nvfoh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_nvfoh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_nvfoh/metadata.json"
    title: "Metadatos de infocapa:layer_deforestacion_2017_nvfoh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_nvfoh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_deforestacion_2017_nvfoh"
    alt_label:
      - "infocapa:layer_deforestacion_2017_nvfoh"
      - "geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_nvfoh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_nvfoh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8056381
      sha256: "29363f36f4297a4251e1b230da91dae1b923594e9d8a583226c53cb5d838e1bb"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_nvfoh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 95120734
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_nvfoh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4919555
      sha256: "b36ad82b70c37038e2af2292d7e7756774f945a325844a27a5bc2afade884d26"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_nvfoh/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_nvfoh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_nvfoh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.548468, -22.867963, -57.564043, -9.694529]
---

# layer_deforestacion_2017_nvfoh

Capa vectorial infocapa:layer_deforestacion_2017_nvfoh de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_deforestacion_2017_nvfoh`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_nvfoh`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_nvfoh)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 137129
- **Extensión WGS84:** `[-69.548468, -22.867963, -57.564043, -9.694529]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_nvfoh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_nvfoh) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2017_nvfoh`).
[^metadata]: Metadatos de infocapa:layer_deforestacion_2017_nvfoh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_nvfoh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2017_nvfoh/datapackage.json`).
