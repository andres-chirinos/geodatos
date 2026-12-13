---
type: "Dataset"
title: "Mapa de temperatura media anual Bolivia_ 2002"
description: "El presente mapa muestra ocho rangos de temperaturas medias anuales que van desde mayor a 25°C, y menor a 7°C, asignados por el estudio del Balance Hídrico y el estudio de Cuencas Hidrográficas de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desar…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_temperaturac"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_temperaturac)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_temperaturac/metadata.json"
    title: "Metadatos de geonode:temperaturac en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_temperaturac/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de temperatura media anual Bolivia_ 2002"
    alt_label:
      - "geonode:temperaturac"
      - "geodatosbolivia_presidencia_geobolivia_geonode_temperaturac"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_temperaturac/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 260338
      sha256: "736f7f3c3b9a8377343b057cb2879ef4ba73bf9b2b8faf2f16ecfade1ba8275f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_temperaturac/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 511649
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_temperaturac/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88441
      sha256: "55133b98164e1e5cb1e8888d4180dd4658d49638119791a8fa42a4ac6ac6336d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_temperaturac/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_temperaturac/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_temperaturac/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.453541, -9.654608]
---

# Mapa de temperatura media anual Bolivia_ 2002

El presente mapa muestra ocho rangos de temperaturas medias anuales que van desde mayor a 25°C, y menor a 7°C, asignados por el estudio del Balance Hídrico y el estudio de Cuencas Hidrográficas de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:temperaturac`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_temperaturac`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_temperaturac)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.453541, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_temperaturac/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_temperaturac) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_temperaturac`).
[^metadata]: Metadatos de geonode:temperaturac en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_temperaturac/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_temperaturac/datapackage.json`).
