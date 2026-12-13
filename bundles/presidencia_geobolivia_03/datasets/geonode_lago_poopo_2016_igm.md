---
type: "Dataset"
title: "Área actual del lago Poopó Estado Plurinacional de Bolivia_ 2016"
description: "Este mapa muestra el área actual del lago Poopó, información actualizada por el Instituto Geográfico Militar."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_2016_igm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_2016_igm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_2016_igm/metadata.json"
    title: "Metadatos de geonode:lago_poopo_2016_igm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_2016_igm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área actual del lago Poopó Estado Plurinacional de Bolivia_ 2016"
    alt_label:
      - "geonode:lago_poopo_2016_igm"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_2016_igm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_2016_igm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7234
      sha256: "1bdbd8f65299981b15caac0aae0b2e5462ad3a9c099d1d566fa7fb49625b225d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_2016_igm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7328
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_2016_igm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25386
      sha256: "c47f8ae93d1513c95b26ee7dbc78df4837e3107a68a17f7b9dd89afe439cbca2"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_2016_igm/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_2016_igm/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_2016_igm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.288513, -18.777364, -67.032818, -18.541846]
---

# Área actual del lago Poopó Estado Plurinacional de Bolivia_ 2016

Este mapa muestra el área actual del lago Poopó, información actualizada por el Instituto Geográfico Militar.

## Ficha técnica

- **Capa original:** `geonode:lago_poopo_2016_igm`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_2016_igm`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_2016_igm)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.288513, -18.777364, -67.032818, -18.541846]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_2016_igm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_2016_igm) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_2016_igm`).
[^metadata]: Metadatos de geonode:lago_poopo_2016_igm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_2016_igm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_2016_igm/datapackage.json`).
