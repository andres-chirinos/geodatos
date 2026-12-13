---
type: "Dataset"
title: "Red Hidrométrica del Estado Plurinacional de Bolivia, 2016"
description: "Este mapa muestra la red hidrométrica del territorio boliviano,son estaciones que miden la profundidad y velocidad del agua, información actualizada por el Instituto Geografico Militar Servicio Nacional de Hidrografía Naval."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica/metadata.json"
    title: "Metadatos de geonode:red_hidrometrica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Hidrométrica del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "geonode:red_hidrometrica"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10492
      sha256: "18e30febe94740bc1feb1400a64ddcf06ee717a65b0bc5df573a515c742a0af3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27154
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30484
      sha256: "ae5b453f71e2a2e746adad4d43031cb169ea07f0489e07e29d20eedbfc500b97"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.247352, -22.730145, -57.505773, -9.704083]
---

# Red Hidrométrica del Estado Plurinacional de Bolivia, 2016

Este mapa muestra la red hidrométrica del territorio boliviano,son estaciones que miden la profundidad y velocidad del agua, información actualizada por el Instituto Geografico Militar Servicio Nacional de Hidrografía Naval.

## Ficha técnica

- **Capa original:** `geonode:red_hidrometrica`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-69.247352, -22.730145, -57.505773, -9.704083]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica`).
[^metadata]: Metadatos de geonode:red_hidrometrica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica/datapackage.json`).
