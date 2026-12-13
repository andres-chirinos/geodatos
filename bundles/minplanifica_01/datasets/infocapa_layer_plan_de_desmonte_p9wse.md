---
type: "Dataset"
title: "layer_plan_de_desmonte_p9wse"
description: "Capa vectorial infocapa:layer_plan_de_desmonte_p9wse de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_de_desmonte_p9wse"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_de_desmonte_p9wse)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_desmonte_p9wse/metadata.json"
    title: "Metadatos de infocapa:layer_plan_de_desmonte_p9wse en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_desmonte_p9wse/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_de_desmonte_p9wse"
    alt_label:
      - "infocapa:layer_plan_de_desmonte_p9wse"
      - "geodatosbolivia_minplanifica_infocapa_layer_plan_de_desmonte_p9wse"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_de_desmonte_p9wse/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1750029
      sha256: "73fd2479c7ec8105ec449e6c27582836f30707f845254a6857365026e26e7304"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_de_desmonte_p9wse/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7190264
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_de_desmonte_p9wse/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 477563
      sha256: "dba46ceee40199e1d8dc6fb6415b366393fa08ec1ac3e4a5dfe374007d667be0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_desmonte_p9wse/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_desmonte_p9wse/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_desmonte_p9wse/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.439206, -22.730196, -57.604395, -10.17255]
---

# layer_plan_de_desmonte_p9wse

Capa vectorial infocapa:layer_plan_de_desmonte_p9wse de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_plan_de_desmonte_p9wse`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_plan_de_desmonte_p9wse`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_de_desmonte_p9wse)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11346
- **Extensión WGS84:** `[-69.439206, -22.730196, -57.604395, -10.17255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_desmonte_p9wse/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_de_desmonte_p9wse) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_de_desmonte_p9wse`).
[^metadata]: Metadatos de infocapa:layer_plan_de_desmonte_p9wse en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_desmonte_p9wse/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_desmonte_p9wse/datapackage.json`).
