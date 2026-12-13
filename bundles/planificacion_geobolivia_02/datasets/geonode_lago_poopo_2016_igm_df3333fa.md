---
type: "Dataset"
title: "Área actual del lago Poopó Estado Plurinacional de Bolivia (2016)"
description: "Información geoespacial del área actual del lago Poopó, información actualizada por el Instituto Geográfico Militar."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_2016_igm_df3333fa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_2016_igm_df3333fa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_2016_igm_df3333fa/metadata.json"
    title: "Metadatos de geonode:lago_poopo_2016_igm_df3333fa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_2016_igm_df3333fa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área actual del lago Poopó Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:lago_poopo_2016_igm_df3333fa"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_2016_igm_df3333fa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_2016_igm_df3333fa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6868
      sha256: "062c8c038d4efce32eed760d211962947a23ba44f0013a345583ea23431c26a3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_2016_igm_df3333fa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7341
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_2016_igm_df3333fa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25386
      sha256: "c47f8ae93d1513c95b26ee7dbc78df4837e3107a68a17f7b9dd89afe439cbca2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_2016_igm_df3333fa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_2016_igm_df3333fa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_2016_igm_df3333fa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.288513, -18.777364, -67.032818, -18.541846]
---

# Área actual del lago Poopó Estado Plurinacional de Bolivia (2016)

Información geoespacial del área actual del lago Poopó, información actualizada por el Instituto Geográfico Militar.

## Ficha técnica

- **Capa original:** `geonode:lago_poopo_2016_igm_df3333fa`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_2016_igm_df3333fa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_2016_igm_df3333fa)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.288513, -18.777364, -67.032818, -18.541846]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_2016_igm_df3333fa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_2016_igm_df3333fa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_2016_igm_df3333fa`).
[^metadata]: Metadatos de geonode:lago_poopo_2016_igm_df3333fa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_2016_igm_df3333fa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_2016_igm_df3333fa/datapackage.json`).
