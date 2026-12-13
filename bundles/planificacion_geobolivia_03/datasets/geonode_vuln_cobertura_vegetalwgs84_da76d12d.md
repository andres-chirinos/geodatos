---
type: "Dataset"
title: "Vuln cobertura vegetal"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_cobertura_vegetalwgs84_da76d12d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_cobertura_vegetalwgs84_da76d12d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_cobertura_vegetalwgs84_da76d12d/metadata.json"
    title: "Metadatos de geonode:vuln_cobertura_vegetalwgs84_da76d12d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_cobertura_vegetalwgs84_da76d12d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln cobertura vegetal"
    alt_label:
      - "geonode:vuln_cobertura_vegetalwgs84_da76d12d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_cobertura_vegetalwgs84_da76d12d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_cobertura_vegetalwgs84_da76d12d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48889
      sha256: "3c0fc373031522c8ec79c9ddb08de56d6697aeaaebdfd1203d7d1de9b6ddedf0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_cobertura_vegetalwgs84_da76d12d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 146520
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_cobertura_vegetalwgs84_da76d12d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71569
      sha256: "06c5119d869389994de72bc865ae40618e7f38f7bc2718a83314e65461106ef9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_cobertura_vegetalwgs84_da76d12d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_cobertura_vegetalwgs84_da76d12d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_cobertura_vegetalwgs84_da76d12d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.904459, -16.219929, -68.493637, -15.853419]
---

# Vuln cobertura vegetal

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_cobertura_vegetalwgs84_da76d12d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_cobertura_vegetalwgs84_da76d12d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_cobertura_vegetalwgs84_da76d12d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-68.904459, -16.219929, -68.493637, -15.853419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_cobertura_vegetalwgs84_da76d12d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_cobertura_vegetalwgs84_da76d12d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_cobertura_vegetalwgs84_da76d12d`).
[^metadata]: Metadatos de geonode:vuln_cobertura_vegetalwgs84_da76d12d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_cobertura_vegetalwgs84_da76d12d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_cobertura_vegetalwgs84_da76d12d/datapackage.json`).
