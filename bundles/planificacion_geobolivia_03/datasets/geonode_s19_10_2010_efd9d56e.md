---
type: "Dataset"
title: "S19 10 2010"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_s19_10_2010_efd9d56e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_s19_10_2010_efd9d56e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_10_2010_efd9d56e/metadata.json"
    title: "Metadatos de geonode:s19_10_2010_efd9d56e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_10_2010_efd9d56e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "S19 10 2010"
    alt_label:
      - "geonode:s19_10_2010_efd9d56e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_s19_10_2010_efd9d56e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_s19_10_2010_efd9d56e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 456994
      sha256: "5c71a98f62f3099469dc5990b2fefe132a32b04dda3654800fd94edab6c2ff7f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_s19_10_2010_efd9d56e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1366038
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_s19_10_2010_efd9d56e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 109994
      sha256: "94b7eb3eb39e22e67ab52a81b2b1e27d643fc75cff581157cc2221f783ddd547"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_10_2010_efd9d56e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_10_2010_efd9d56e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_10_2010_efd9d56e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.0, -15.0, -66.0, -10.0]
---

# S19 10 2010

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:s19_10_2010_efd9d56e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_s19_10_2010_efd9d56e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_s19_10_2010_efd9d56e)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-72.0, -15.0, -66.0, -10.0]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_10_2010_efd9d56e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_s19_10_2010_efd9d56e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_s19_10_2010_efd9d56e`).
[^metadata]: Metadatos de geonode:s19_10_2010_efd9d56e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_10_2010_efd9d56e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_10_2010_efd9d56e/datapackage.json`).
