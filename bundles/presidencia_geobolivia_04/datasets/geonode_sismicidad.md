---
type: "Dataset"
title: "Mapa de áreas segun grado de sismicidad en Bolivia_ 2002"
description: "Para el presente mapa se identificaron dos grados de sismicidad con niveles moderados a bajos, tomando como referencia las zonas de la costa del Pacifico en Chile y Perú como zonas de alta sismicidad, a partir de esta información se generó una zonificación de áreas con actividad sísmica baja y medi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sismicidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sismicidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismicidad/metadata.json"
    title: "Metadatos de geonode:sismicidad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismicidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas segun grado de sismicidad en Bolivia_ 2002"
    alt_label:
      - "geonode:sismicidad"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sismicidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sismicidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 511453
      sha256: "d436560d69431689949cf3cbc01c7aeaaba14964fac79cfea9e27655ea446dad"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sismicidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1158473
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sismicidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 134337
      sha256: "6f147096a9ee21f1127abade9b18a5b33b9ac43f965776029fc4dcb102190061"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismicidad/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismicidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismicidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.136198, -22.90803, -62.721013, -16.339284]
---

# Mapa de áreas segun grado de sismicidad en Bolivia_ 2002

Para el presente mapa se identificaron dos grados de sismicidad con niveles moderados a bajos, tomando como referencia las zonas de la costa del Pacifico en Chile y Perú como zonas de alta sismicidad, a partir de esta información se generó una zonificación de áreas con actividad sísmica baja y media, las cuales están representadas en el mapa por por un tramado de cuadricula y rombos. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002, a escala 1: 1000000.

## Ficha técnica

- **Capa original:** `geonode:sismicidad`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sismicidad`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sismicidad)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 125
- **Extensión WGS84:** `[-67.136198, -22.90803, -62.721013, -16.339284]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismicidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sismicidad) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sismicidad`).
[^metadata]: Metadatos de geonode:sismicidad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismicidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismicidad/datapackage.json`).
