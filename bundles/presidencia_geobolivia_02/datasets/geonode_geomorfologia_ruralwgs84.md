---
type: "Dataset"
title: "Mapa Geomorfológico del Área Rural del Municipio de La Paz"
description: "El mapa presenta información espacial y las características de la distribución de las unidades geomorfológicas en el área rural en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_ruralwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_ruralwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_ruralwgs84/metadata.json"
    title: "Metadatos de geonode:geomorfologia_ruralwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_ruralwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Geomorfológico del Área Rural del Municipio de La Paz"
    alt_label:
      - "geonode:geomorfologia_ruralwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_ruralwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_ruralwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 305723
      sha256: "80c6a1c8eddd3be8bbb46ee7414714beaf1028f63dc3765df4011f7db5c54ea5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_ruralwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 965644
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_ruralwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99722
      sha256: "6ca6de8c405c9f497d0109e463fc3d1f39ad190c3e536a98764ce686354d4d3b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_ruralwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_ruralwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_ruralwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.242476, -16.608977, -67.622841, -15.766429]
---

# Mapa Geomorfológico del Área Rural del Municipio de La Paz

El mapa presenta información espacial  y las características de la distribución de las unidades geomorfológicas en el área rural en el Municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:geomorfologia_ruralwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_ruralwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_ruralwgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 79
- **Extensión WGS84:** `[-68.242476, -16.608977, -67.622841, -15.766429]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_ruralwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_ruralwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geomorfologia_ruralwgs84`).
[^metadata]: Metadatos de geonode:geomorfologia_ruralwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_ruralwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geomorfologia_ruralwgs84/datapackage.json`).
