---
type: "Dataset"
title: "Mapa de la Gran Planimetría de la Ciudad del Municpio de La Paz"
description: "El mapa de “La Gran Planimetría de la Ciudad”, es un mosaico de 627 planimetrías zonales entre aprobadas, ajustadas y en proceso de elaboración. Este documento obedece a un proceso de actualización constante, en base a las modificaciones urbanas que presenta el territorio municipal de La Paz. Elabo…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planimetria1wgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planimetria1wgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetria1wgs84/metadata.json"
    title: "Metadatos de geonode:planimetria1wgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetria1wgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de la Gran Planimetría de la Ciudad del Municpio de La Paz"
    alt_label:
      - "geonode:planimetria1wgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_planimetria1wgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planimetria1wgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1796219
      sha256: "8e17870f68bcc7f51b9c8462268c7c9e27af6b6ebc86b3b432d387e8a8c11167"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planimetria1wgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5057677
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planimetria1wgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 297281
      sha256: "1dca42e5d6a331e808c98b60118812d2d5c8a7ef86307a4c552796127eccbdef"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetria1wgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetria1wgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetria1wgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170967, -16.645158, -68.026444, -16.436267]
---

# Mapa de la Gran Planimetría de la Ciudad del Municpio de La Paz

El mapa de “La Gran Planimetría de la Ciudad”, es un mosaico de 627 planimetrías zonales entre aprobadas, ajustadas y en proceso de elaboración. Este documento obedece a un proceso de actualización constante, en base a las modificaciones urbanas que presenta el territorio municipal de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:planimetria1wgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_planimetria1wgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planimetria1wgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 586
- **Extensión WGS84:** `[-68.170967, -16.645158, -68.026444, -16.436267]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetria1wgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planimetria1wgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planimetria1wgs84`).
[^metadata]: Metadatos de geonode:planimetria1wgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetria1wgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetria1wgs84/datapackage.json`).
