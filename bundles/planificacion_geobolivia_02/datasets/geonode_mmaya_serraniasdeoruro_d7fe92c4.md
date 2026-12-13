---
type: "Dataset"
title: "Serranías de Oruro - GAM Oruro"
description: "Información Geográfica de las Serranía de Oruro, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_serraniasdeoruro_d7fe92c4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_serraniasdeoruro_d7fe92c4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_serraniasdeoruro_d7fe92c4/metadata.json"
    title: "Metadatos de geonode:mmaya_serraniasdeoruro_d7fe92c4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_serraniasdeoruro_d7fe92c4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Serranías de Oruro - GAM Oruro"
    alt_label:
      - "geonode:mmaya_serraniasdeoruro_d7fe92c4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_serraniasdeoruro_d7fe92c4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_serraniasdeoruro_d7fe92c4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3077
      sha256: "33e6be602ea1c2a4aa2f0911aae77c6ec3bde326884cd7a59f46e0514b8ec0ac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_serraniasdeoruro_d7fe92c4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1455
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_serraniasdeoruro_d7fe92c4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17308
      sha256: "5f8b3ac318103a39974c9d5cd1355d7a7736c3933a8bc22b784cb503d932eea7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_serraniasdeoruro_d7fe92c4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_serraniasdeoruro_d7fe92c4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_serraniasdeoruro_d7fe92c4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.133692, -17.978665, -67.11863, -17.964828]
---

# Serranías de Oruro - GAM Oruro

Información Geográfica de las Serranía de Oruro, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013.

## Ficha técnica

- **Capa original:** `geonode:mmaya_serraniasdeoruro_d7fe92c4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_serraniasdeoruro_d7fe92c4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_serraniasdeoruro_d7fe92c4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.133692, -17.978665, -67.11863, -17.964828]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_serraniasdeoruro_d7fe92c4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_serraniasdeoruro_d7fe92c4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_serraniasdeoruro_d7fe92c4`).
[^metadata]: Metadatos de geonode:mmaya_serraniasdeoruro_d7fe92c4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_serraniasdeoruro_d7fe92c4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_serraniasdeoruro_d7fe92c4/datapackage.json`).
