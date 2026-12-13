---
type: "Dataset"
title: "Amenaza sequia sinsaat2000"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_sinsaat2000_ad7247a7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_sinsaat2000_ad7247a7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_sinsaat2000_ad7247a7/metadata.json"
    title: "Metadatos de geonode:amenaza_sequia_sinsaat2000_ad7247a7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_sinsaat2000_ad7247a7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza sequia sinsaat2000"
    alt_label:
      - "geonode:amenaza_sequia_sinsaat2000_ad7247a7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_sinsaat2000_ad7247a7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_sinsaat2000_ad7247a7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 164072
      sha256: "18f5ee8119006911dbf9df5b287a04735d8a16cb7daf1c1b0154f76437bb5070"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_sinsaat2000_ad7247a7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 363210
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_sinsaat2000_ad7247a7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72517
      sha256: "ccde9fa86998f934d4656c1bec2f6c745c97ee3c70e8e386498acf4643ce6397"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_sinsaat2000_ad7247a7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_sinsaat2000_ad7247a7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_sinsaat2000_ad7247a7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.646198, -22.90476, -57.455267, -9.67262]
---

# Amenaza sequia sinsaat2000

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:amenaza_sequia_sinsaat2000_ad7247a7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_sinsaat2000_ad7247a7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_sinsaat2000_ad7247a7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.646198, -22.90476, -57.455267, -9.67262]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_sinsaat2000_ad7247a7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_sinsaat2000_ad7247a7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_sinsaat2000_ad7247a7`).
[^metadata]: Metadatos de geonode:amenaza_sequia_sinsaat2000_ad7247a7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_sinsaat2000_ad7247a7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_sinsaat2000_ad7247a7/datapackage.json`).
