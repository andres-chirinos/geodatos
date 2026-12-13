---
type: "Dataset"
title: "layer_estado_actual_de_8bsnx"
description: "Capa vectorial infocapa:layer_estado_actual_de_8bsnx de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_8bsnx"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_8bsnx)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_8bsnx/metadata.json"
    title: "Metadatos de infocapa:layer_estado_actual_de_8bsnx en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_8bsnx/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_estado_actual_de_8bsnx"
    alt_label:
      - "infocapa:layer_estado_actual_de_8bsnx"
      - "geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_8bsnx"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_8bsnx/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29406
      sha256: "4f4abe5b7936a40ec874991b9e9804c8939375bf64c74be7622bbb0dd5b7b627"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_8bsnx/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 128914
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_8bsnx/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48744
      sha256: "64373ec0b537498ce4fb4be471cdb2e44f3f09ad5fd8dc6bdda681521ebdfe08"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_8bsnx/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_8bsnx/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_8bsnx/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.250556, -22.726516, -57.7155, -10.666]
---

# layer_estado_actual_de_8bsnx

Capa vectorial infocapa:layer_estado_actual_de_8bsnx de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_estado_actual_de_8bsnx`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_8bsnx`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_8bsnx)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 158
- **Extensión WGS84:** `[-69.250556, -22.726516, -57.7155, -10.666]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_8bsnx/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_8bsnx) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_8bsnx`).
[^metadata]: Metadatos de infocapa:layer_estado_actual_de_8bsnx en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_8bsnx/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_8bsnx/datapackage.json`).
