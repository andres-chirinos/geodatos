---
type: "Dataset"
title: "Mapa de Circuitos Turisticos Rurales en el Municipio de La Paz"
description: "El mapa presenta información espacial de los circuitos turisticos en el área rural en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_ruraleswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_ruraleswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_ruraleswgs84/metadata.json"
    title: "Metadatos de geonode:circuitos_turisticos_ruraleswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_ruraleswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Circuitos Turisticos Rurales en el Municipio de La Paz"
    alt_label:
      - "geonode:circuitos_turisticos_ruraleswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_ruraleswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_ruraleswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 49496
      sha256: "25189738f662855baba4ae448cfc5170d99bef0303337aab998ae7886ed08f6b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_ruraleswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 92222
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_ruraleswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27505
      sha256: "ff4b3dbb76f88c0700e10aa5ddf34ef083feaa79edd2a6604500c70410422b30"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_ruraleswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_ruraleswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_ruraleswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.157211, -16.474114, -67.645057, -15.684658]
---

# Mapa de Circuitos Turisticos Rurales en el Municipio de La Paz

El mapa presenta información espacial de los circuitos turisticos en el área rural en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:circuitos_turisticos_ruraleswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_ruraleswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_ruraleswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.157211, -16.474114, -67.645057, -15.684658]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_ruraleswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_ruraleswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_ruraleswgs84`).
[^metadata]: Metadatos de geonode:circuitos_turisticos_ruraleswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_ruraleswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_ruraleswgs84/datapackage.json`).
