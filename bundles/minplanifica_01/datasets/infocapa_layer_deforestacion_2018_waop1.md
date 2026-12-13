---
type: "Dataset"
title: "layer_deforestacion_2018_waop1"
description: "Capa vectorial infocapa:layer_deforestacion_2018_waop1 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2018_waop1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2018_waop1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2018_waop1/metadata.json"
    title: "Metadatos de infocapa:layer_deforestacion_2018_waop1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2018_waop1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_deforestacion_2018_waop1"
    alt_label:
      - "infocapa:layer_deforestacion_2018_waop1"
      - "geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2018_waop1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2018_waop1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9471945
      sha256: "86a54fbde1cc66d1bf3c86f7668aec238282d79e0fbec0ddaca1b502035a1c8b"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2018_waop1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 115631439
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2018_waop1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5698561
      sha256: "d970e7622521e6750791c8872f29010239ea7c53657af6f0b910c306a78146c5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2018_waop1/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2018_waop1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2018_waop1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.546851, -22.862034, -57.462983, -9.683749]
---

# layer_deforestacion_2018_waop1

Capa vectorial infocapa:layer_deforestacion_2018_waop1 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_deforestacion_2018_waop1`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2018_waop1`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2018_waop1)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 177831
- **Extensión WGS84:** `[-69.546851, -22.862034, -57.462983, -9.683749]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2018_waop1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2018_waop1) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2018_waop1`).
[^metadata]: Metadatos de infocapa:layer_deforestacion_2018_waop1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2018_waop1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2018_waop1/datapackage.json`).
