---
type: "Dataset"
title: "Establecimientos de Salud Bolivia (2024)"
description: "Información geográfica de la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud, la cobertura cuenta con información acerca de los diferentes tipos de establecimiento. Elaborado por el Ministerio de Salud con datos actualizados al año 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_est_salud_bolivia_2b276f2f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_est_salud_bolivia_2b276f2f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_salud_bolivia_2b276f2f/metadata.json"
    title: "Metadatos de geonode:est_salud_bolivia_2b276f2f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_salud_bolivia_2b276f2f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de Salud Bolivia (2024)"
    alt_label:
      - "geonode:est_salud_bolivia_2b276f2f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_est_salud_bolivia_2b276f2f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_est_salud_bolivia_2b276f2f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 266740
      sha256: "c2a28700fa8f08df98366b28e462b5ca8edfc0d53a4034972d992ac638895286"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_est_salud_bolivia_2b276f2f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2331568
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_est_salud_bolivia_2b276f2f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108816
      sha256: "30380195562407346c817a8b1383b9f912dacfced693d93e88abcd4d0f2007bd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_salud_bolivia_2b276f2f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_salud_bolivia_2b276f2f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_salud_bolivia_2b276f2f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564326, -22.851448, -57.712307, -9.704484]
---

# Establecimientos de Salud Bolivia (2024)

Información geográfica de la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud, la cobertura cuenta con información acerca de los diferentes tipos de establecimiento. Elaborado por el Ministerio de Salud con datos actualizados al año 2016.

## Ficha técnica

- **Capa original:** `geonode:est_salud_bolivia_2b276f2f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_est_salud_bolivia_2b276f2f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_est_salud_bolivia_2b276f2f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3205
- **Extensión WGS84:** `[-69.564326, -22.851448, -57.712307, -9.704484]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_salud_bolivia_2b276f2f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_est_salud_bolivia_2b276f2f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_est_salud_bolivia_2b276f2f`).
[^metadata]: Metadatos de geonode:est_salud_bolivia_2b276f2f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_salud_bolivia_2b276f2f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_salud_bolivia_2b276f2f/datapackage.json`).
