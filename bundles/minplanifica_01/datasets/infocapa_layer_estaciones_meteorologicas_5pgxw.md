---
type: "Dataset"
title: "layer_estaciones_meteorologicas_5pgxw"
description: "Capa vectorial infocapa:layer_estaciones_meteorologicas_5pgxw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_5pgxw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_5pgxw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_5pgxw/metadata.json"
    title: "Metadatos de infocapa:layer_estaciones_meteorologicas_5pgxw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_5pgxw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_estaciones_meteorologicas_5pgxw"
    alt_label:
      - "infocapa:layer_estaciones_meteorologicas_5pgxw"
      - "geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_5pgxw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_5pgxw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46424
      sha256: "d56d03fe0452508a7fdc440ae47d6db75a7fbb3b20925308d33033d2de4a3dba"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_5pgxw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 345631
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_5pgxw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47556
      sha256: "fc3a505a1a74307cc5c7ede11005d1bded19cef1d6cc2edeb620c7b06178b9dd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_5pgxw/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_5pgxw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_5pgxw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4864, -22.78611, -57.819167, -10.813773]
---

# layer_estaciones_meteorologicas_5pgxw

Capa vectorial infocapa:layer_estaciones_meteorologicas_5pgxw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_estaciones_meteorologicas_5pgxw`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_5pgxw`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_5pgxw)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 404
- **Extensión WGS84:** `[-69.4864, -22.78611, -57.819167, -10.813773]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_5pgxw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_5pgxw) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_5pgxw`).
[^metadata]: Metadatos de infocapa:layer_estaciones_meteorologicas_5pgxw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_5pgxw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_5pgxw/datapackage.json`).
