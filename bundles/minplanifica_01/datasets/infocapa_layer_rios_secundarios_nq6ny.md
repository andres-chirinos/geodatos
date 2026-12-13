---
type: "Dataset"
title: "layer_rios_secundarios_nq6ny"
description: "Capa vectorial infocapa:layer_rios_secundarios_nq6ny de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_nq6ny"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_nq6ny)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_nq6ny/metadata.json"
    title: "Metadatos de infocapa:layer_rios_secundarios_nq6ny en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_nq6ny/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_rios_secundarios_nq6ny"
    alt_label:
      - "infocapa:layer_rios_secundarios_nq6ny"
      - "geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_nq6ny"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_nq6ny/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5802867
      sha256: "12924479433ff8624fabb797e90bd7d3430bf016fb8c39fbeb7462ace759b76e"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_nq6ny/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20693644
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_nq6ny/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2127477
      sha256: "22e54a2b74084fd0696c5f71e53b5f51af487551d7bca66982597c080633324c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_nq6ny/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_nq6ny/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_nq6ny/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.639169, -22.893175, -57.570952, -10.655635]
---

# layer_rios_secundarios_nq6ny

Capa vectorial infocapa:layer_rios_secundarios_nq6ny de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_rios_secundarios_nq6ny`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_nq6ny`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_nq6ny)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32455
- **Extensión WGS84:** `[-69.639169, -22.893175, -57.570952, -10.655635]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_nq6ny/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_nq6ny) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_nq6ny`).
[^metadata]: Metadatos de infocapa:layer_rios_secundarios_nq6ny en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_nq6ny/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_nq6ny/datapackage.json`).
