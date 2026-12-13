---
type: "Dataset"
title: "layer_sistemas_epsas_7qwa9"
description: "Capa vectorial infospie:layer_sistemas_epsas_7qwa9 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_sistemas_epsas_7qwa9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_sistemas_epsas_7qwa9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_sistemas_epsas_7qwa9/metadata.json"
    title: "Metadatos de infospie:layer_sistemas_epsas_7qwa9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_sistemas_epsas_7qwa9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sistemas_epsas_7qwa9"
    alt_label:
      - "infospie:layer_sistemas_epsas_7qwa9"
      - "geodatosbolivia_minplanifica_infospie_layer_sistemas_epsas_7qwa9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_sistemas_epsas_7qwa9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 148811
      sha256: "b2445a19e326509e3f5bf2d5f4c80acb0cc20b154675f1c27a0d4d988003cc53"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_sistemas_epsas_7qwa9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 420655
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_sistemas_epsas_7qwa9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 78240
      sha256: "2e6090816d8964b3e13685c75d0275afdb3fc37055ba339661a7f31ba65e34dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_sistemas_epsas_7qwa9/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_sistemas_epsas_7qwa9/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_sistemas_epsas_7qwa9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.186667, -16.7123, -67.990067, -16.428617]
---

# layer_sistemas_epsas_7qwa9

Capa vectorial infospie:layer_sistemas_epsas_7qwa9 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_sistemas_epsas_7qwa9`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_sistemas_epsas_7qwa9`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_sistemas_epsas_7qwa9)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.186667, -16.7123, -67.990067, -16.428617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_sistemas_epsas_7qwa9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_sistemas_epsas_7qwa9) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_sistemas_epsas_7qwa9`).
[^metadata]: Metadatos de infospie:layer_sistemas_epsas_7qwa9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_sistemas_epsas_7qwa9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_sistemas_epsas_7qwa9/datapackage.json`).
