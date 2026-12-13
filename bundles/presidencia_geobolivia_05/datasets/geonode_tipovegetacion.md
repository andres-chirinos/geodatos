---
type: "Dataset"
title: "Mapa de vegetación en el departamento de Santa Cruz escala 100000"
description: "Este mapa temático presenta los diferentes tipos de vegetación de manera organizada, para establecer la clasificación de la aptitud de la tierra, obtenidas mediante un trabajo de campo e información secundaria. concebido como un instrumento regulador, en el cual se integran el valor ambiental de lo…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tipovegetacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tipovegetacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tipovegetacion/metadata.json"
    title: "Metadatos de geonode:tipovegetacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tipovegetacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de vegetación en el departamento de Santa Cruz escala 100000"
    alt_label:
      - "geonode:tipovegetacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tipovegetacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tipovegetacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21506321
      sha256: "7b463e353bad1589f7fc1916ee69157637f53ccaae509d7c017fcaeea26bfd82"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tipovegetacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 70802802
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tipovegetacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 15238986
      sha256: "13ecd61ce60caf7c512a680037f1d57c1c1ad0d17da8b79f9e76d41a7e6e4f60"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tipovegetacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tipovegetacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tipovegetacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.838272, -20.469907, -57.453496, -13.4728]
---

# Mapa de vegetación en el departamento de Santa Cruz escala 100000

Este mapa temático presenta los diferentes tipos de vegetación de manera organizada, para establecer la clasificación de la aptitud de la tierra, obtenidas mediante un trabajo de campo e información secundaria. concebido como un instrumento regulador, en el cual se integran el valor ambiental de los recursos naturales y su interacción con los valores sociales y económicos. Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:tipovegetacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tipovegetacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tipovegetacion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23241
- **Extensión WGS84:** `[-64.838272, -20.469907, -57.453496, -13.4728]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tipovegetacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tipovegetacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tipovegetacion`).
[^metadata]: Metadatos de geonode:tipovegetacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tipovegetacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tipovegetacion/datapackage.json`).
