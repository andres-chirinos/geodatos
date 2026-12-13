---
type: "Dataset"
title: "Concesiones Forestales"
description: "El mapa presenta una representación visual de las áreas específicas de tierras fiscales donde se permite la actividad de explotación forestal bajo regulaciones específicas, identificando las áreas asignadas para la gestión sostenible de los recursos forestales."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_concesiones_forestales_fgww4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_concesiones_forestales_fgww4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_concesiones_forestales_fgww4/metadata.json"
    title: "Metadatos de infospie:layer_concesiones_forestales_fgww4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_concesiones_forestales_fgww4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Concesiones Forestales"
    alt_label:
      - "infospie:layer_concesiones_forestales_fgww4"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_concesiones_forestales_fgww4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_concesiones_forestales_fgww4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 126561
      sha256: "70c48d93bcd4d3d9273b1f58a5fb704ac5d35599131a89785c8519f2d125604b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_concesiones_forestales_fgww4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 490619
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_concesiones_forestales_fgww4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60128
      sha256: "2203172f665ec28a0636eddd303b27b30a8e21a8ae50db78d7909c8f78667940"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_concesiones_forestales_fgww4/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_concesiones_forestales_fgww4/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_concesiones_forestales_fgww4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.457785, -22.21489, -57.758788, -9.794344]
---

# Concesiones Forestales

El mapa presenta una representación visual de las áreas específicas de tierras fiscales donde se permite la actividad de explotación forestal bajo regulaciones específicas, identificando las áreas asignadas para la gestión sostenible de los recursos forestales.

## Ficha técnica

- **Capa original:** `infospie:layer_concesiones_forestales_fgww4`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_concesiones_forestales_fgww4`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_concesiones_forestales_fgww4)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 161
- **Extensión WGS84:** `[-69.457785, -22.21489, -57.758788, -9.794344]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_concesiones_forestales_fgww4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_concesiones_forestales_fgww4) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_concesiones_forestales_fgww4`).
[^metadata]: Metadatos de infospie:layer_concesiones_forestales_fgww4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_concesiones_forestales_fgww4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_concesiones_forestales_fgww4/datapackage.json`).
