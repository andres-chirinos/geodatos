---
type: "Dataset"
title: "Amenaza helada sinsaat2000"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_sinsaat2000_be769f4c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_sinsaat2000_be769f4c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_sinsaat2000_be769f4c/metadata.json"
    title: "Metadatos de geonode:amenaza_helada_sinsaat2000_be769f4c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_sinsaat2000_be769f4c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza helada sinsaat2000"
    alt_label:
      - "geonode:amenaza_helada_sinsaat2000_be769f4c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_sinsaat2000_be769f4c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_sinsaat2000_be769f4c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 163262
      sha256: "40ad7ca219a6b268740e75c8f0766a981fd08803d9440e3362c19d416e79aeaa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_sinsaat2000_be769f4c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 362150
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_sinsaat2000_be769f4c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71800
      sha256: "5eb1d035e9ca6132b61dc5c45f1b34d73897cfc094deede47e9c8fa3a9a78ef5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_sinsaat2000_be769f4c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_sinsaat2000_be769f4c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_sinsaat2000_be769f4c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642155, -22.906144, -57.451225, -9.674005]
---

# Amenaza helada sinsaat2000

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:amenaza_helada_sinsaat2000_be769f4c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_sinsaat2000_be769f4c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_sinsaat2000_be769f4c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.642155, -22.906144, -57.451225, -9.674005]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_sinsaat2000_be769f4c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_sinsaat2000_be769f4c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_sinsaat2000_be769f4c`).
[^metadata]: Metadatos de geonode:amenaza_helada_sinsaat2000_be769f4c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_sinsaat2000_be769f4c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_sinsaat2000_be769f4c/datapackage.json`).
