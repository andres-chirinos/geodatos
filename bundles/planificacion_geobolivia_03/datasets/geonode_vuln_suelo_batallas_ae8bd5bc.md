---
type: "Dataset"
title: "Vuln suelo batallas"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_batallas_ae8bd5bc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_batallas_ae8bd5bc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_batallas_ae8bd5bc/metadata.json"
    title: "Metadatos de geonode:vuln_suelo_batallas_ae8bd5bc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_batallas_ae8bd5bc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln suelo batallas"
    alt_label:
      - "geonode:vuln_suelo_batallas_ae8bd5bc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_batallas_ae8bd5bc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_batallas_ae8bd5bc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31409
      sha256: "3eac9f5d5a76b8adb208cca36ed5926f1ac667617a16da299e87f8bf2f25d0a4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_batallas_ae8bd5bc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 87371
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_batallas_ae8bd5bc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 92809
      sha256: "1fcbd54103270745cb270998aebfe12f18706608e07fedeea5debd4c7dba7d39"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_batallas_ae8bd5bc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_batallas_ae8bd5bc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_batallas_ae8bd5bc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.621695, -16.383316, -68.206466, -16.004833]
---

# Vuln suelo batallas

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_suelo_batallas_ae8bd5bc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_batallas_ae8bd5bc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_batallas_ae8bd5bc)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.621695, -16.383316, -68.206466, -16.004833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_batallas_ae8bd5bc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_batallas_ae8bd5bc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_batallas_ae8bd5bc`).
[^metadata]: Metadatos de geonode:vuln_suelo_batallas_ae8bd5bc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_batallas_ae8bd5bc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_batallas_ae8bd5bc/datapackage.json`).
