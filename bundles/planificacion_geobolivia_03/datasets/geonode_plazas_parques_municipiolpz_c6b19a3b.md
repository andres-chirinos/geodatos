---
type: "Dataset"
title: "Plazas y Parques en la Ciudad de La Paz (2019)"
description: "Localización de plazas y parques ubicadas en la ciudad de La Paz, información obtenida del Gobierno Autónomo Municipal de La Paz a julio 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plazas_parques_municipiolpz_c6b19a3b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_plazas_parques_municipiolpz_c6b19a3b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_parques_municipiolpz_c6b19a3b/metadata.json"
    title: "Metadatos de geonode:plazas_parques_municipiolpz_c6b19a3b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_parques_municipiolpz_c6b19a3b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plazas y Parques en la Ciudad de La Paz (2019)"
    alt_label:
      - "geonode:plazas_parques_municipiolpz_c6b19a3b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_plazas_parques_municipiolpz_c6b19a3b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plazas_parques_municipiolpz_c6b19a3b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18424
      sha256: "b931b3c55b03ed133ebddfd14fba86f112368c756b9460c0fc5a316e170de625"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plazas_parques_municipiolpz_c6b19a3b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 89350
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plazas_parques_municipiolpz_c6b19a3b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25568
      sha256: "7e7505fa028f5438cfb0631e62b6d84092d0ef25e5a1c57af419500c1446fa2a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_parques_municipiolpz_c6b19a3b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_parques_municipiolpz_c6b19a3b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_parques_municipiolpz_c6b19a3b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165811, -16.59012, -67.669822, -15.767983]
---

# Plazas y Parques en la Ciudad de La Paz (2019)

Localización de plazas y parques ubicadas en la ciudad de La Paz, información obtenida del Gobierno Autónomo Municipal de La Paz a julio 2019.

## Ficha técnica

- **Capa original:** `geonode:plazas_parques_municipiolpz_c6b19a3b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_plazas_parques_municipiolpz_c6b19a3b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plazas_parques_municipiolpz_c6b19a3b)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 270
- **Extensión WGS84:** `[-68.165811, -16.59012, -67.669822, -15.767983]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_parques_municipiolpz_c6b19a3b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_plazas_parques_municipiolpz_c6b19a3b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plazas_parques_municipiolpz_c6b19a3b`).
[^metadata]: Metadatos de geonode:plazas_parques_municipiolpz_c6b19a3b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_parques_municipiolpz_c6b19a3b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_parques_municipiolpz_c6b19a3b/datapackage.json`).
