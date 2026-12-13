---
type: "Dataset"
title: "Cuenca plata"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_plata_3785088a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuenca_plata_3785088a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_plata_3785088a/metadata.json"
    title: "Metadatos de geonode:cuenca_plata_3785088a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_plata_3785088a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuenca plata"
    alt_label:
      - "geonode:cuenca_plata_3785088a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cuenca_plata_3785088a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_plata_3785088a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28376
      sha256: "9d4490f4dcab50fba192c8f5dc3068e907b043c12f9b5ff696230c58e7f011a1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_plata_3785088a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 270058
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_plata_3785088a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44877
      sha256: "33b48d84b742cbca15c413208a5ac1a2171a3cd6ddb23aa069447a39186a6fa7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_plata_3785088a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_plata_3785088a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_plata_3785088a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.008333, -34.616667, -43.583333, -14.141667]
---

# Cuenca plata

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:cuenca_plata_3785088a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cuenca_plata_3785088a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_plata_3785088a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.008333, -34.616667, -43.583333, -14.141667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_plata_3785088a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuenca_plata_3785088a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_plata_3785088a`).
[^metadata]: Metadatos de geonode:cuenca_plata_3785088a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_plata_3785088a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_plata_3785088a/datapackage.json`).
