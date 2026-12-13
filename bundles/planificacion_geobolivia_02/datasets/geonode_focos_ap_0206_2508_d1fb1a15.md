---
type: "Dataset"
title: "Focos ap 0206 2508"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2508_d1fb1a15"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2508_d1fb1a15)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2508_d1fb1a15/metadata.json"
    title: "Metadatos de geonode:focos_ap_0206_2508_d1fb1a15 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2508_d1fb1a15/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Focos ap 0206 2508"
    alt_label:
      - "geonode:focos_ap_0206_2508_d1fb1a15"
      - "geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2508_d1fb1a15"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2508_d1fb1a15/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30049
      sha256: "617ccd6d2b19996a0a0b7769030ec2ed432060a3d70cef106933885c1e2126c7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2508_d1fb1a15/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 185775
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2508_d1fb1a15/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45368
      sha256: "a77801ffb5526e034591b9d147eb3567d9555a576ba20907ee9a9790c1168a93"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2508_d1fb1a15/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2508_d1fb1a15/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2508_d1fb1a15/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.06444, -21.98357, -58.27065, -9.84922]
---

# Focos ap 0206 2508

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:focos_ap_0206_2508_d1fb1a15`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2508_d1fb1a15`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2508_d1fb1a15)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 413
- **Extensión WGS84:** `[-69.06444, -21.98357, -58.27065, -9.84922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2508_d1fb1a15/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2508_d1fb1a15) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2508_d1fb1a15`).
[^metadata]: Metadatos de geonode:focos_ap_0206_2508_d1fb1a15 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2508_d1fb1a15/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2508_d1fb1a15/datapackage.json`).
