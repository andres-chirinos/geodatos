---
type: "Dataset"
title: "layer_pobreza_lger6"
description: "Capa vectorial infocapa:layer_pobreza_lger6 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pobreza_lger6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_pobreza_lger6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_lger6/metadata.json"
    title: "Metadatos de infocapa:layer_pobreza_lger6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_lger6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_pobreza_lger6"
    alt_label:
      - "infocapa:layer_pobreza_lger6"
      - "geodatosbolivia_minplanifica_infocapa_layer_pobreza_lger6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pobreza_lger6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19107529
      sha256: "897b767757a6fd7a4e3ede833c8bf888d76d178483f5d8c92dbe22e15d0b14ff"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pobreza_lger6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 67890191
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pobreza_lger6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7707855
      sha256: "bac1b45ffa40ba9d20746cde3bef4d70723852379e4fc02cb525fe4a04771020"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_lger6/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_lger6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_lger6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644574, -22.905507, -57.454508, -9.670546]
---

# layer_pobreza_lger6

Capa vectorial infocapa:layer_pobreza_lger6 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_pobreza_lger6`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_pobreza_lger6`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pobreza_lger6)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1230
- **Extensión WGS84:** `[-69.644574, -22.905507, -57.454508, -9.670546]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_lger6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_pobreza_lger6) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pobreza_lger6`).
[^metadata]: Metadatos de infocapa:layer_pobreza_lger6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_lger6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_lger6/datapackage.json`).
