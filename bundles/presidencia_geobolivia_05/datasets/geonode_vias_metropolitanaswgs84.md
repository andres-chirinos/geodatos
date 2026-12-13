---
type: "Dataset"
title: "Mapa de Vias Metropolitanas en el Municipio de La Paz"
description: "El mapa presneta informcaión espacial de las vias metropolitanas en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_metropolitanaswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_metropolitanaswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_metropolitanaswgs84/metadata.json"
    title: "Metadatos de geonode:vias_metropolitanaswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_metropolitanaswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Vias Metropolitanas en el Municipio de La Paz"
    alt_label:
      - "geonode:vias_metropolitanaswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vias_metropolitanaswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_metropolitanaswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 59302
      sha256: "9a8d5da21f63f0b33b9b87944835d85ea1f88ce1837bd37ffe7a41fd5aa0107a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_metropolitanaswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 127054
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_metropolitanaswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68814
      sha256: "16e3ba622f0b89309c70cc4c71095d8ddbed7d37d0ed22545d1633c071412b53"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_metropolitanaswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_metropolitanaswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_metropolitanaswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.513136, -17.875131, -66.816007, -14.45407]
---

# Mapa de Vias Metropolitanas en el Municipio de La Paz

El mapa presneta informcaión espacial de las vias metropolitanas en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:vias_metropolitanaswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vias_metropolitanaswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_metropolitanaswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-69.513136, -17.875131, -66.816007, -14.45407]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_metropolitanaswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_metropolitanaswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_metropolitanaswgs84`).
[^metadata]: Metadatos de geonode:vias_metropolitanaswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_metropolitanaswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_metropolitanaswgs84/datapackage.json`).
