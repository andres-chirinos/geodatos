---
type: "Dataset"
title: "Presencia de arena"
description: "El mapa presenta las áreas donde este tipo de sedimento se encuentra presente en el suelo."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_arena_7wmth"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_arena_7wmth)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_arena_7wmth/metadata.json"
    title: "Metadatos de infospie:layer_presencia_de_arena_7wmth en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_arena_7wmth/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Presencia de arena"
    alt_label:
      - "infospie:layer_presencia_de_arena_7wmth"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_arena_7wmth"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_arena_7wmth/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10964636
      sha256: "648485261504baf5bf46b9b67b6a81d2e581da8da76444093b975dec8e02f41c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_arena_7wmth/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40343598
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_arena_7wmth/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6086846
      sha256: "50031d94488a63975496130bd09e16bb720e172fdd61344810f728a462a4f8fc"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_arena_7wmth/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_arena_7wmth/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_arena_7wmth/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.639534, -22.904238, -57.454434, -9.673073]
---

# Presencia de arena

El mapa presenta las áreas donde este tipo de sedimento se encuentra presente en el suelo.

## Ficha técnica

- **Capa original:** `infospie:layer_presencia_de_arena_7wmth`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_arena_7wmth`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_arena_7wmth)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1706
- **Extensión WGS84:** `[-69.639534, -22.904238, -57.454434, -9.673073]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_arena_7wmth/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_arena_7wmth) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_arena_7wmth`).
[^metadata]: Metadatos de infospie:layer_presencia_de_arena_7wmth en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_arena_7wmth/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_arena_7wmth/datapackage.json`).
