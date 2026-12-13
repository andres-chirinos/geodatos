---
type: "Dataset"
title: "Mapa de Localización de Alojamientos y Albergues en el Municipio de La Paz"
description: "El mapa presenta información espacial de la localización de alojamiento y albergues en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_alojamientos_y_albergueswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_alojamientos_y_albergueswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alojamientos_y_albergueswgs84/metadata.json"
    title: "Metadatos de geonode:alojamientos_y_albergueswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alojamientos_y_albergueswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Localización de Alojamientos y Albergues en el Municipio de La Paz"
    alt_label:
      - "geonode:alojamientos_y_albergueswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_alojamientos_y_albergueswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_alojamientos_y_albergueswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2214
      sha256: "f99929861fe72a52bae5b121e2ed561648db0c00025bb59e37dba4b831572e9b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_alojamientos_y_albergueswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1720
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_alojamientos_y_albergueswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17313
      sha256: "5e7a57856d135a43b39a23a97c86ed1bfe2f236580956dd8faa09b465eac6abf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alojamientos_y_albergueswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alojamientos_y_albergueswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alojamientos_y_albergueswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.206431, -16.417917, -68.056543, -16.066343]
---

# Mapa de Localización de Alojamientos y Albergues en el Municipio de La Paz

El mapa presenta información espacial de la localización de alojamiento y albergues en el Municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:alojamientos_y_albergueswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_alojamientos_y_albergueswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_alojamientos_y_albergueswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.206431, -16.417917, -68.056543, -16.066343]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alojamientos_y_albergueswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_alojamientos_y_albergueswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_alojamientos_y_albergueswgs84`).
[^metadata]: Metadatos de geonode:alojamientos_y_albergueswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alojamientos_y_albergueswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alojamientos_y_albergueswgs84/datapackage.json`).
