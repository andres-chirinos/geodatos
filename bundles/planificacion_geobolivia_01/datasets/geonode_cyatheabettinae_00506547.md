---
type: "Dataset"
title: "Cyatheabettinae"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cyatheabettinae_00506547"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cyatheabettinae_00506547)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cyatheabettinae_00506547/metadata.json"
    title: "Metadatos de geonode:cyatheabettinae_00506547 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cyatheabettinae_00506547/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cyatheabettinae"
    alt_label:
      - "geonode:cyatheabettinae_00506547"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cyatheabettinae_00506547"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cyatheabettinae_00506547/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4252
      sha256: "8c70985ad6fe49013a7edc0a4e17776635baae4d6a3c8ace9dc9062caaefaedd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cyatheabettinae_00506547/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45155
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cyatheabettinae_00506547/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26509
      sha256: "2e322e43367ba71ba11f9b4b5915b25730771bf58c7d859627b6a3f86f9af5a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cyatheabettinae_00506547/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cyatheabettinae_00506547/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cyatheabettinae_00506547/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.108328, -14.699998, -68.749994, -14.316664]
---

# Cyatheabettinae

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:cyatheabettinae_00506547`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cyatheabettinae_00506547`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cyatheabettinae_00506547)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-69.108328, -14.699998, -68.749994, -14.316664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cyatheabettinae_00506547/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cyatheabettinae_00506547) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cyatheabettinae_00506547`).
[^metadata]: Metadatos de geonode:cyatheabettinae_00506547 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cyatheabettinae_00506547/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cyatheabettinae_00506547/datapackage.json`).
