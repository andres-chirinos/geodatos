---
type: "Dataset"
title: "Mapa de zonas de colonizacion de Bolivia_ 2009"
description: "El mapa muestra la distribución de la colonización de las zonas donde la población ocupa un espacio determinado: A, B, C, D, E, F central, F norte, F sud oriental, G, Rurrenabaque Eva Eva, Caranavi, Florida, Alto Beni. Elaborado por el Sistema Nacional de Información para el Desarrollo del Minister…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_colonizacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zonas_colonizacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_colonizacion/metadata.json"
    title: "Metadatos de geonode:zonas_colonizacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_colonizacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de zonas de colonizacion de Bolivia_ 2009"
    alt_label:
      - "geonode:zonas_colonizacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_zonas_colonizacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_colonizacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 124790
      sha256: "76e31d2f6abaddba581f49f45f8a5692f7e3c3197b3c8b24dbcd3f9b4689cf6b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_colonizacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 254675
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_colonizacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50930
      sha256: "5c4d6ed2050ed07a4e8f6dc7e6fc2c0e73b8f4aff5624911cb93609e9e69eb57"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_colonizacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_colonizacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_colonizacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.068823, -22.246272, -58.55478, -11.889635]
---

# Mapa de zonas de colonizacion de Bolivia_ 2009

El mapa muestra la distribución de la colonización de las zonas donde la población ocupa un espacio determinado: A, B, C, D, E, F central, F norte, F sud oriental, G, Rurrenabaque Eva Eva, Caranavi, Florida, Alto Beni. Elaborado por el Sistema Nacional de Información para el Desarrollo del Ministerio de Planificación del Desarrollo en el año 2009.

## Ficha técnica

- **Capa original:** `geonode:zonas_colonizacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_zonas_colonizacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_colonizacion)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-69.068823, -22.246272, -58.55478, -11.889635]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_colonizacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zonas_colonizacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_colonizacion`).
[^metadata]: Metadatos de geonode:zonas_colonizacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_colonizacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_colonizacion/datapackage.json`).
