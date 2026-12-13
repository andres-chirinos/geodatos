---
type: "Dataset"
title: "Vuln suelo"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_wgs84_65d20501"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_wgs84_65d20501)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_wgs84_65d20501/metadata.json"
    title: "Metadatos de geonode:vuln_suelo_wgs84_65d20501 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_wgs84_65d20501/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln suelo"
    alt_label:
      - "geonode:vuln_suelo_wgs84_65d20501"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_wgs84_65d20501"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_wgs84_65d20501/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37786
      sha256: "49b901aab6a65019700aac64f5b273e207b86ca58cb0393ef0cdb3c2443ab766"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_wgs84_65d20501/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 97069
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_wgs84_65d20501/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83298
      sha256: "d99fa531afefe4adfbbdfc6bac950cd9903f0985f9f088e17e11ff8f57a2977d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_wgs84_65d20501/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_wgs84_65d20501/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_wgs84_65d20501/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.904459, -16.219929, -68.493637, -15.853419]
---

# Vuln suelo

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_suelo_wgs84_65d20501`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_wgs84_65d20501`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_wgs84_65d20501)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.904459, -16.219929, -68.493637, -15.853419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_wgs84_65d20501/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_wgs84_65d20501) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_wgs84_65d20501`).
[^metadata]: Metadatos de geonode:vuln_suelo_wgs84_65d20501 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_wgs84_65d20501/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_wgs84_65d20501/datapackage.json`).
