---
type: "Dataset"
title: "layer_presencia_de_arena_qe4ma"
description: "Capa vectorial infocapa:layer_presencia_de_arena_qe4ma de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_qe4ma"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_qe4ma)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_qe4ma/metadata.json"
    title: "Metadatos de infocapa:layer_presencia_de_arena_qe4ma en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_qe4ma/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_presencia_de_arena_qe4ma"
    alt_label:
      - "infocapa:layer_presencia_de_arena_qe4ma"
      - "geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_qe4ma"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_qe4ma/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10964495
      sha256: "15959aea864a59dfab5ffe51e9a2edd832aed8447f20bff80d0a022b5e87ebee"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_qe4ma/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40343461
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_qe4ma/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6086604
      sha256: "5da45a3e4cfcda879ead6409d86021a9e1d40ba16335bad87f46e151162109f4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_qe4ma/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_qe4ma/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_qe4ma/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.639534, -22.904238, -57.454434, -9.673073]
---

# layer_presencia_de_arena_qe4ma

Capa vectorial infocapa:layer_presencia_de_arena_qe4ma de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_presencia_de_arena_qe4ma`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_qe4ma`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_qe4ma)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1706
- **Extensión WGS84:** `[-69.639534, -22.904238, -57.454434, -9.673073]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_qe4ma/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_qe4ma) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_presencia_de_arena_qe4ma`).
[^metadata]: Metadatos de infocapa:layer_presencia_de_arena_qe4ma en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_qe4ma/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_presencia_de_arena_qe4ma/datapackage.json`).
