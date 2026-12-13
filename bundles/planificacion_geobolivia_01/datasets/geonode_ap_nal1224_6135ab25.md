---
type: "Dataset"
title: "Ap nal1224"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ap_nal1224_6135ab25"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ap_nal1224_6135ab25)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_nal1224_6135ab25/metadata.json"
    title: "Metadatos de geonode:ap_nal1224_6135ab25 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_nal1224_6135ab25/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ap nal1224"
    alt_label:
      - "geonode:ap_nal1224_6135ab25"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ap_nal1224_6135ab25"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ap_nal1224_6135ab25/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1544680
      sha256: "55d3e373506962352b29d6b6c21a8fcff12cf3373f97af0d7f10a497134b8790"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ap_nal1224_6135ab25/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8177498
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ap_nal1224_6135ab25/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 283094
      sha256: "feb37b3e0c94f968740f0e9d63c21b458f845cd5f1655308a2c526ef747e2129"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_nal1224_6135ab25/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_nal1224_6135ab25/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_nal1224_6135ab25/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.9007, -57.454202, -11.278329]
---

# Ap nal1224

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:ap_nal1224_6135ab25`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ap_nal1224_6135ab25`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ap_nal1224_6135ab25)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 274
- **Extensión WGS84:** `[-69.361466, -22.9007, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_nal1224_6135ab25/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ap_nal1224_6135ab25) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ap_nal1224_6135ab25`).
[^metadata]: Metadatos de geonode:ap_nal1224_6135ab25 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_nal1224_6135ab25/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_nal1224_6135ab25/datapackage.json`).
