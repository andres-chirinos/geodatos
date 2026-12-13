---
type: "Dataset"
title: "LP 03/03/2016"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_03032016_4ef771fa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_03032016_4ef771fa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_03032016_4ef771fa/metadata.json"
    title: "Metadatos de geonode:lp_03032016_4ef771fa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_03032016_4ef771fa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LP 03/03/2016"
    alt_label:
      - "geonode:lp_03032016_4ef771fa"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lp_03032016_4ef771fa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_03032016_4ef771fa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 929655
      sha256: "c991f164af7a67fe72f3258140b0c8fb2179fe166129ecfb5ec032af5c62a9df"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_03032016_4ef771fa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2344275
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_03032016_4ef771fa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 121249
      sha256: "200b1475caef2c30a957720869fc1636811982a29b7e35b525ee2399b2530508"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_03032016_4ef771fa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_03032016_4ef771fa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_03032016_4ef771fa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.257201, -19.135979, -66.80996, -18.58797]
---

# LP 03/03/2016

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:lp_03032016_4ef771fa`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lp_03032016_4ef771fa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_03032016_4ef771fa)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.257201, -19.135979, -66.80996, -18.58797]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_03032016_4ef771fa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_03032016_4ef771fa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_03032016_4ef771fa`).
[^metadata]: Metadatos de geonode:lp_03032016_4ef771fa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_03032016_4ef771fa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_03032016_4ef771fa/datapackage.json`).
