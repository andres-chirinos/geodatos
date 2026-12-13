---
type: "Dataset"
title: "Mapa Estaciones Policiales del Municipio El Alto 2015"
description: "La información geográfica muestra la ubicación y características de las Estaciones Policiales del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información obtenida del Altas Geográfico del Municipio de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_estacion_policial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_estacion_policial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_estacion_policial/metadata.json"
    title: "Metadatos de geonode:elalto_estacion_policial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_estacion_policial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Estaciones Policiales del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_estacion_policial"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_estacion_policial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_estacion_policial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18928
      sha256: "bd140ef06e23b4567d3413306160dfe8f8e09e2e59826860bb8f8360f507523e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_estacion_policial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 52067
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_estacion_policial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26846
      sha256: "c3a9d58e73b9db8d2e8d67f9b73acf431dbcb70f331d332af0b744152302046e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_estacion_policial/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_estacion_policial/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_estacion_policial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.25042, -16.566011, -68.145619, -16.468041]
---

# Mapa Estaciones Policiales del Municipio El Alto 2015

La información geográfica muestra la ubicación y características de las Estaciones Policiales del Municipio de El Alto, con sistema de referencia  WGS84, proyección UTM Zona 19Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_estacion_policial`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_estacion_policial`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_estacion_policial)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 83
- **Extensión WGS84:** `[-68.25042, -16.566011, -68.145619, -16.468041]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_estacion_policial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_estacion_policial) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_estacion_policial`).
[^metadata]: Metadatos de geonode:elalto_estacion_policial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_estacion_policial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_estacion_policial/datapackage.json`).
