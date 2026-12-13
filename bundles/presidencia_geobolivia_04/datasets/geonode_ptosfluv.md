---
type: "Dataset"
title: "Mapa de puertos fluviales de Bolivia_ 2002"
description: "Este mapa digital muestra la distribución de todos los puertos fluviales existentes en Bolivia, determinando la localización de todos los puntos sobre ríos navegables destinados y orientados especialmente al flujo de mercancías, personas, información y actividades portuarias. a partir de informació…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ptosfluv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ptosfluv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ptosfluv/metadata.json"
    title: "Metadatos de geonode:ptosfluv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ptosfluv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de puertos fluviales de Bolivia_ 2002"
    alt_label:
      - "geonode:ptosfluv"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ptosfluv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ptosfluv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2398
      sha256: "8a1448e896d4288f5e5ab3fd96318e08349bc2f969bfedd9f16b48d48a0d27ae"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ptosfluv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2880
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ptosfluv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18230
      sha256: "d21bbca6cb8a10107bf9a8c865d653d8aa5938bcfb83b4d6f14791ed80c7e782"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ptosfluv/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ptosfluv/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ptosfluv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.11077, -20.031713, -57.6812, -9.622793]
---

# Mapa de puertos fluviales de Bolivia_ 2002

Este mapa digital muestra la distribución de todos los puertos fluviales existentes en Bolivia, determinando la localización de todos los puntos sobre ríos navegables destinados y orientados especialmente al flujo de mercancías, personas, información y actividades portuarias. a partir de información producida por Servicio Nacional de Hidrografía Naval. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:ptosfluv`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ptosfluv`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ptosfluv)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.11077, -20.031713, -57.6812, -9.622793]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ptosfluv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ptosfluv) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ptosfluv`).
[^metadata]: Metadatos de geonode:ptosfluv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ptosfluv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ptosfluv/datapackage.json`).
