---
type: "Dataset"
title: "Mapa de Centros Secundarios en el Municipio de La Paz"
description: "El mapa muestra información espacial de la identificación de los centros secundarios por comunidad en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_secundarioswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centros_secundarioswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_secundarioswgs84/metadata.json"
    title: "Metadatos de geonode:centros_secundarioswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_secundarioswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Centros Secundarios en el Municipio de La Paz"
    alt_label:
      - "geonode:centros_secundarioswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_centros_secundarioswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centros_secundarioswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2160
      sha256: "6115b2c2813c4130e1a7ae0cc394ea74f25ad22398c9ade7e4e03e7cc03c1d79"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centros_secundarioswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1253
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centros_secundarioswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17415
      sha256: "cbbe44c478775db0bc02354b5e4b159eba2db56feb07fba0630c4c4eda9eb6bc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_secundarioswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_secundarioswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_secundarioswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17588, -16.201482, -67.715357, -15.724833]
---

# Mapa de Centros Secundarios en el Municipio de La Paz

El mapa muestra información espacial de la identificación de los centros secundarios por comunidad en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:centros_secundarioswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_centros_secundarioswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_secundarioswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.17588, -16.201482, -67.715357, -15.724833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_secundarioswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centros_secundarioswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_secundarioswgs84`).
[^metadata]: Metadatos de geonode:centros_secundarioswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_secundarioswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_secundarioswgs84/datapackage.json`).
