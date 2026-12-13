---
type: "Dataset"
title: "Área Antigua del Lago Poopó del Estado Plurinacional de Bolivia_ 2016"
description: "Este mapa identifica la área antigua del Lago Poopo, elaborado por el Instituto Geográfico Militar – IGM Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_antiguo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_antiguo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_antiguo/metadata.json"
    title: "Metadatos de geonode:lago_poopo_antiguo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_antiguo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Antigua del Lago Poopó del Estado Plurinacional de Bolivia_ 2016"
    alt_label:
      - "geonode:lago_poopo_antiguo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_antiguo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_antiguo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11568
      sha256: "f4da198edcd26885dc9335e9979ec387d9950f0cac537e1b5afd9057ebaef128"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_antiguo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15449
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_antiguo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25920
      sha256: "5ba2804f4e7d2cfdb2529b348e63248a8cef1719e5b439ca1d2525b15dd9398a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_antiguo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_antiguo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_antiguo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.415318, -19.17942, -66.834374, -18.454166]
---

# Área Antigua del Lago Poopó del Estado Plurinacional de Bolivia_ 2016

Este mapa identifica la área antigua del Lago Poopo, elaborado por el Instituto Geográfico Militar – IGM Bolivia.

## Ficha técnica

- **Capa original:** `geonode:lago_poopo_antiguo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_antiguo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_antiguo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.415318, -19.17942, -66.834374, -18.454166]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_antiguo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_antiguo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lago_poopo_antiguo`).
[^metadata]: Metadatos de geonode:lago_poopo_antiguo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_antiguo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lago_poopo_antiguo/datapackage.json`).
