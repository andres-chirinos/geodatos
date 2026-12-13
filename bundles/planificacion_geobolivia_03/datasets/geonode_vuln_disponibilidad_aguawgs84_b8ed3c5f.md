---
type: "Dataset"
title: "Vuln disponibilidad agua"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f/metadata.json"
    title: "Metadatos de geonode:vuln_disponibilidad_aguawgs84_b8ed3c5f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln disponibilidad agua"
    alt_label:
      - "geonode:vuln_disponibilidad_aguawgs84_b8ed3c5f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 174750
      sha256: "162acfebd7de36f64b311e14bf31cb8aa464c4815fc2079e704718abe5f23c07"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 544091
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76280
      sha256: "090fd9af4ce9a380f4d231392fecc8c5e7ccbcf8e4d9f88cf270b1bda7264a7a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.904459, -16.219929, -68.493637, -15.853419]
---

# Vuln disponibilidad agua

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_disponibilidad_aguawgs84_b8ed3c5f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-68.904459, -16.219929, -68.493637, -15.853419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f`).
[^metadata]: Metadatos de geonode:vuln_disponibilidad_aguawgs84_b8ed3c5f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidad_aguawgs84_b8ed3c5f/datapackage.json`).
