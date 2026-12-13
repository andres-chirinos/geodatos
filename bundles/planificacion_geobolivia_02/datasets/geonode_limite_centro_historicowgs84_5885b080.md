---
type: "Dataset"
title: "Límite del Centro Histórico en el Municipio de La Paz (2013)"
description: "Información geoespacial de la identificación los límites del centro histórico en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limite_centro_historicowgs84_5885b080"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limite_centro_historicowgs84_5885b080)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_centro_historicowgs84_5885b080/metadata.json"
    title: "Metadatos de geonode:limite_centro_historicowgs84_5885b080 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_centro_historicowgs84_5885b080/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite del Centro Histórico en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:limite_centro_historicowgs84_5885b080"
      - "geodatosbolivia_planificacion_geobolivia_geonode_limite_centro_historicowgs84_5885b080"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limite_centro_historicowgs84_5885b080/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5510
      sha256: "c08b350c011e9abb70f33cded68914185d3326be3cfc6b7a7b1478d389f559c9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limite_centro_historicowgs84_5885b080/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5695
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limite_centro_historicowgs84_5885b080/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17979
      sha256: "83b3b273ec4982784f541727f4cca53a56ab6f44533508634f35b92bc5bc6f46"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_centro_historicowgs84_5885b080/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_centro_historicowgs84_5885b080/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_centro_historicowgs84_5885b080/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.141202, -16.545455, -68.077915, -16.490393]
---

# Límite del Centro Histórico en el Municipio de La Paz (2013)

Información geoespacial de la identificación los límites del centro histórico en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:limite_centro_historicowgs84_5885b080`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_limite_centro_historicowgs84_5885b080`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limite_centro_historicowgs84_5885b080)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.141202, -16.545455, -68.077915, -16.490393]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_centro_historicowgs84_5885b080/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limite_centro_historicowgs84_5885b080) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limite_centro_historicowgs84_5885b080`).
[^metadata]: Metadatos de geonode:limite_centro_historicowgs84_5885b080 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_centro_historicowgs84_5885b080/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_centro_historicowgs84_5885b080/datapackage.json`).
