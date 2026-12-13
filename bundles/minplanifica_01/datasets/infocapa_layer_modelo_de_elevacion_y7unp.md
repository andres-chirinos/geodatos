---
type: "Dataset"
title: "layer_modelo_de_elevacion_y7unp"
description: "Capa vectorial infocapa:layer_modelo_de_elevacion_y7unp de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_y7unp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_y7unp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_y7unp/metadata.json"
    title: "Metadatos de infocapa:layer_modelo_de_elevacion_y7unp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_y7unp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_modelo_de_elevacion_y7unp"
    alt_label:
      - "infocapa:layer_modelo_de_elevacion_y7unp"
      - "geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_y7unp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_y7unp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19102181
      sha256: "e5e6bed6ff1eff965e131e5c5e088cd179d3b55d5da77091a5997c5b999d9d48"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_y7unp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 67908358
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_y7unp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7774483
      sha256: "d154ae946a9cb11b233bf80ac7bde13d00f703147e27727eb0b75ceaa180155a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_y7unp/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_y7unp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_y7unp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644574, -22.905507, -57.454508, -9.670546]
---

# layer_modelo_de_elevacion_y7unp

Capa vectorial infocapa:layer_modelo_de_elevacion_y7unp de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_modelo_de_elevacion_y7unp`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_y7unp`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_y7unp)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1230
- **Extensión WGS84:** `[-69.644574, -22.905507, -57.454508, -9.670546]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_y7unp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_y7unp) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_modelo_de_elevacion_y7unp`).
[^metadata]: Metadatos de infocapa:layer_modelo_de_elevacion_y7unp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_y7unp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_modelo_de_elevacion_y7unp/datapackage.json`).
