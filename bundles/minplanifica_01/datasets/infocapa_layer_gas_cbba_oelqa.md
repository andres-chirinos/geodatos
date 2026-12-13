---
type: "Dataset"
title: "layer_gas_cbba_oelqa"
description: "Capa vectorial infocapa:layer_gas_cbba_oelqa de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_gas_cbba_oelqa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_gas_cbba_oelqa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_gas_cbba_oelqa/metadata.json"
    title: "Metadatos de infocapa:layer_gas_cbba_oelqa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_gas_cbba_oelqa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_gas_cbba_oelqa"
    alt_label:
      - "infocapa:layer_gas_cbba_oelqa"
      - "geodatosbolivia_minplanifica_infocapa_layer_gas_cbba_oelqa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_gas_cbba_oelqa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10320
      sha256: "bcd21c348a9b64ec724bfdc76178e8a4769bea6115bdb9eb31c9ae6888595e5a"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_gas_cbba_oelqa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19573
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_gas_cbba_oelqa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26592
      sha256: "fbf0862944b94225be15af360626fb0210a3c91c85306e97fdfa3b6bbd809d84"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_gas_cbba_oelqa/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_gas_cbba_oelqa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_gas_cbba_oelqa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.20816, -17.45904, -66.107848, -17.335213]
---

# layer_gas_cbba_oelqa

Capa vectorial infocapa:layer_gas_cbba_oelqa de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_gas_cbba_oelqa`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_gas_cbba_oelqa`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_gas_cbba_oelqa)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-66.20816, -17.45904, -66.107848, -17.335213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_gas_cbba_oelqa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_gas_cbba_oelqa) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_gas_cbba_oelqa`).
[^metadata]: Metadatos de infocapa:layer_gas_cbba_oelqa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_gas_cbba_oelqa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_gas_cbba_oelqa/datapackage.json`).
