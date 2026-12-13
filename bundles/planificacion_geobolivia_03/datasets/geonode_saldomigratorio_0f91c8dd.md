---
type: "Dataset"
title: "Tasa neta de migración por provincias en Bolivia (2002)"
description: "Información geoespacial de las mayores tasas de expulsión migratoria están localizadas principalmente en los departamentos de Oruro, Potosí, Chuquisaca, Sur de La Paz y Cochabamba cuyos emigrantes se dirigen a los principales centros urbanos . La información fue elaborado por la Unidad de Ordenamie…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_saldomigratorio_0f91c8dd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_saldomigratorio_0f91c8dd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_saldomigratorio_0f91c8dd/metadata.json"
    title: "Metadatos de geonode:saldomigratorio_0f91c8dd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_saldomigratorio_0f91c8dd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa neta de migración por provincias en Bolivia (2002)"
    alt_label:
      - "geonode:saldomigratorio_0f91c8dd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_saldomigratorio_0f91c8dd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_saldomigratorio_0f91c8dd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 616496
      sha256: "864f0b51f681f380a4e32e9be3fb0095aee0e3b7681fcf147c7667d8429366ba"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_saldomigratorio_0f91c8dd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1834020
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_saldomigratorio_0f91c8dd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 198836
      sha256: "ec023cf3e66313770c72d8c7267f6b9a46721f5a8b7a1c7799eb9f7c90e80f54"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_saldomigratorio_0f91c8dd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_saldomigratorio_0f91c8dd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_saldomigratorio_0f91c8dd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.656309, -22.898313, -57.475271, -9.652377]
---

# Tasa neta de migración por provincias en Bolivia (2002)

Información geoespacial de las mayores tasas de expulsión migratoria están localizadas principalmente en los departamentos de Oruro, Potosí, Chuquisaca, Sur de La Paz y Cochabamba cuyos emigrantes se dirigen a los principales centros urbanos . La información fue elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:saldomigratorio_0f91c8dd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_saldomigratorio_0f91c8dd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_saldomigratorio_0f91c8dd)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-69.656309, -22.898313, -57.475271, -9.652377]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_saldomigratorio_0f91c8dd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_saldomigratorio_0f91c8dd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_saldomigratorio_0f91c8dd`).
[^metadata]: Metadatos de geonode:saldomigratorio_0f91c8dd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_saldomigratorio_0f91c8dd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_saldomigratorio_0f91c8dd/datapackage.json`).
