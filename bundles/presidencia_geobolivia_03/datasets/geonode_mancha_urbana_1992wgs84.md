---
type: "Dataset"
title: "Mapa de la mancha urbana del Municipio de La Paz_ 1992"
description: "El mapa muestra información de extensión espacial de la mancha urbana en el Municipio de La Paz en el año 1992. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1992wgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1992wgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1992wgs84/metadata.json"
    title: "Metadatos de geonode:mancha_urbana_1992wgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1992wgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de la mancha urbana del Municipio de La Paz_ 1992"
    alt_label:
      - "geonode:mancha_urbana_1992wgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1992wgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1992wgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 232626
      sha256: "3103ba6514be12f14abf223d33d685e5a7480ba3a0e8b734eadad61073c6e732"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1992wgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 466670
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1992wgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99899
      sha256: "34b6aab9ddcf8b55ce6a10d231326dfdfb57011664b94ed7f1e429cfc0dab4b2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1992wgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1992wgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1992wgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171144, -16.583427, -68.028436, -16.443936]
---

# Mapa de la mancha urbana del Municipio de La Paz_ 1992

El mapa muestra información de extensión espacial de la mancha urbana en el Municipio de La Paz en el año 1992. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana_1992wgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1992wgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1992wgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.171144, -16.583427, -68.028436, -16.443936]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1992wgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1992wgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1992wgs84`).
[^metadata]: Metadatos de geonode:mancha_urbana_1992wgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1992wgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1992wgs84/datapackage.json`).
