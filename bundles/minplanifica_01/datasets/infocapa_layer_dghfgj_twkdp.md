---
type: "Dataset"
title: "layer_dghfgj_twkdp"
description: "Capa vectorial infocapa:layer_dghfgj_twkdp de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_dghfgj_twkdp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_dghfgj_twkdp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dghfgj_twkdp/metadata.json"
    title: "Metadatos de infocapa:layer_dghfgj_twkdp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dghfgj_twkdp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_dghfgj_twkdp"
    alt_label:
      - "infocapa:layer_dghfgj_twkdp"
      - "geodatosbolivia_minplanifica_infocapa_layer_dghfgj_twkdp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_dghfgj_twkdp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 148920
      sha256: "9187303c0331f9d43815f3ae74bad427a89df6b759e5171e91a0c013bc669bcc"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_dghfgj_twkdp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1103054
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_dghfgj_twkdp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 79462
      sha256: "d6ad78d9c7a884ae96fd0765a60ba72e6973d901c64ff97d3a95ab5b9667a47f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dghfgj_twkdp/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dghfgj_twkdp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dghfgj_twkdp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.530126, -22.717941, -59.714741, -14.819743]
---

# layer_dghfgj_twkdp

Capa vectorial infocapa:layer_dghfgj_twkdp de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_dghfgj_twkdp`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_dghfgj_twkdp`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_dghfgj_twkdp)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1902
- **Extensión WGS84:** `[-69.530126, -22.717941, -59.714741, -14.819743]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dghfgj_twkdp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_dghfgj_twkdp) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_dghfgj_twkdp`).
[^metadata]: Metadatos de infocapa:layer_dghfgj_twkdp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dghfgj_twkdp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dghfgj_twkdp/datapackage.json`).
