---
type: "Dataset"
title: "Ubicación de los Cines en la Ciudad de La Paz (2013)"
description: "Información geoespacial de la identificación de cines en la ciudad de La Paz del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cineswgs84_dcc1d142"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cineswgs84_dcc1d142)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cineswgs84_dcc1d142/metadata.json"
    title: "Metadatos de geonode:cineswgs84_dcc1d142 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cineswgs84_dcc1d142/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de los Cines en la Ciudad de La Paz (2013)"
    alt_label:
      - "geonode:cineswgs84_dcc1d142"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cineswgs84_dcc1d142"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cineswgs84_dcc1d142/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4089
      sha256: "0119a6b08abb4d75d88c98312ec7207e1a0627301ad3f6366acdbc0454c92c79"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cineswgs84_dcc1d142/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4030
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cineswgs84_dcc1d142/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18597
      sha256: "c83f21e4859b9594f2f3ab48d51e5a0a15e587417ffd9a96add8020ca65f52f9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cineswgs84_dcc1d142/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cineswgs84_dcc1d142/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cineswgs84_dcc1d142/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.13818, -16.541797, -68.088448, -16.493562]
---

# Ubicación de los Cines en la Ciudad de La Paz (2013)

Información geoespacial de la identificación de cines en la ciudad de La Paz del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:cineswgs84_dcc1d142`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cineswgs84_dcc1d142`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cineswgs84_dcc1d142)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.13818, -16.541797, -68.088448, -16.493562]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cineswgs84_dcc1d142/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cineswgs84_dcc1d142) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cineswgs84_dcc1d142`).
[^metadata]: Metadatos de geonode:cineswgs84_dcc1d142 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cineswgs84_dcc1d142/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cineswgs84_dcc1d142/datapackage.json`).
