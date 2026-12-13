---
type: "Dataset"
title: "Mapa de densidad poblacional del Municipio de La Paz, 2013"
description: "El mapa muestra información de la densidad poblacional de la ciudad de La Paz por zonas. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_poblacionalwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad_poblacionalwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_poblacionalwgs84/metadata.json"
    title: "Metadatos de geonode:densidad_poblacionalwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_poblacionalwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de densidad poblacional del Municipio de La Paz, 2013"
    alt_label:
      - "geonode:densidad_poblacionalwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_densidad_poblacionalwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_poblacionalwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 237040
      sha256: "c4262020b01be3edcbe13cdfc31397ca79d5147a52beac86d7deb985b68c8d7f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_poblacionalwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 863848
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_poblacionalwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 231138
      sha256: "0e310de181a43a99538b2f90de0d43bf962e30f43fa220ca75711bbe1dba2b8f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_poblacionalwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_poblacionalwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_poblacionalwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.61701, -68.01973, -16.42464]
---

# Mapa de densidad poblacional del Municipio de La Paz, 2013

El mapa muestra información  de la densidad poblacional de la ciudad de La Paz por zonas.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:densidad_poblacionalwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_densidad_poblacionalwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_poblacionalwgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 611
- **Extensión WGS84:** `[-68.17166, -16.61701, -68.01973, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_poblacionalwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad_poblacionalwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_poblacionalwgs84`).
[^metadata]: Metadatos de geonode:densidad_poblacionalwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_poblacionalwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_poblacionalwgs84/datapackage.json`).
