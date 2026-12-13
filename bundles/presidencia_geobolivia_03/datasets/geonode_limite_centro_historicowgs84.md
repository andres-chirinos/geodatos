---
type: "Dataset"
title: "Mapa del Limite del Centro Histórico en el Municipio de La Paz"
description: "El mapa permite identificar los limites del centro histórico en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_centro_historicowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limite_centro_historicowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_centro_historicowgs84/metadata.json"
    title: "Metadatos de geonode:limite_centro_historicowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_centro_historicowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del Limite del Centro Histórico en el Municipio de La Paz"
    alt_label:
      - "geonode:limite_centro_historicowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_limite_centro_historicowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_centro_historicowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5923
      sha256: "7e70f74a9f3d516a24cc4d4578469b5df3e8cc13d7c577128b6351c0a0878e1d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_centro_historicowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5669
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_centro_historicowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17979
      sha256: "83b3b273ec4982784f541727f4cca53a56ab6f44533508634f35b92bc5bc6f46"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_centro_historicowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_centro_historicowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_centro_historicowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.141202, -16.545455, -68.077915, -16.490393]
---

# Mapa del Limite del Centro Histórico en el Municipio de La Paz

El mapa permite identificar los limites del centro histórico en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:limite_centro_historicowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_limite_centro_historicowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_centro_historicowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.141202, -16.545455, -68.077915, -16.490393]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_centro_historicowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limite_centro_historicowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_centro_historicowgs84`).
[^metadata]: Metadatos de geonode:limite_centro_historicowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_centro_historicowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_centro_historicowgs84/datapackage.json`).
