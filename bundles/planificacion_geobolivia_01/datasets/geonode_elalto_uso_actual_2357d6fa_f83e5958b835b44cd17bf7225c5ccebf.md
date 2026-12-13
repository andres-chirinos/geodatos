---
type: "Dataset"
title: "El Alto uso actual"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_uso_actual_2357d6fa_f83e5958b83_e36063374b49"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_uso_actual_2357d6fa_f83e5958b83_e36063374b49)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf/metadata.json"
    title: "Metadatos de geonode:elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "El Alto uso actual"
    alt_label:
      - "geonode:elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_uso_actual_2357d6fa_f83e5958b83_e36063374b49"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_uso_actual_2357d6fa_f83e5958b83_e36063374b49/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 53136
      sha256: "3d9e1e56778501752794f8a577d1882344558ffdd5eb53c4b7839412de56ee15"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_uso_actual_2357d6fa_f83e5958b83_e36063374b49/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 167418
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_uso_actual_2357d6fa_f83e5958b83_e36063374b49/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53478
      sha256: "354dfac17aba576d3a75d8fa3d2e9340a37084fe1565528dcc0f0f8664748526"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.32013, -16.666984, -68.128809, -16.278679]
---

# El Alto uso actual

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_uso_actual_2357d6fa_f83e5958b83_e36063374b49`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_uso_actual_2357d6fa_f83e5958b83_e36063374b49)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.32013, -16.666984, -68.128809, -16.278679]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_uso_actual_2357d6fa_f83e5958b83_e36063374b49) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_uso_actual_2357d6fa_f83e5958b83_e36063374b49`).
[^metadata]: Metadatos de geonode:elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_uso_actual_2357d6fa_f83e5958b835b44cd17bf7225c5ccebf/datapackage.json`).
