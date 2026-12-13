---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Salud, Bolivia"
description: "Muestra la ubicación de Centros de Salud ubicados en el área del Plan Director de la Cuenca del Río Guadalquivir. Diferencia entre postas de primer nivel, centros de segundo nivel y hospitales de tercer nivel. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_estsalud_4e2133f1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_estsalud_4e2133f1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_estsalud_4e2133f1/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_estsalud_4e2133f1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_estsalud_4e2133f1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Salud, Bolivia"
    alt_label:
      - "geonode:cguadalquivir_estsalud_4e2133f1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_estsalud_4e2133f1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_estsalud_4e2133f1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6043
      sha256: "3b55f3637548f9026f60ce328801ab34d7564e4c8804b8b2c6e2df45aedf9c69"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_estsalud_4e2133f1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13998
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_estsalud_4e2133f1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22446
      sha256: "5a6b558bb7a349ff594d3e3d1c5724928ff83d0d9d67c6e833f04a60f95b22ea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_estsalud_4e2133f1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_estsalud_4e2133f1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_estsalud_4e2133f1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.981583, -22.000428, -64.439, -21.342]
---

# Plan Director de la Cuenca Río Guadalquivir - Salud, Bolivia

Muestra la ubicación de Centros de Salud ubicados en el área del Plan Director de la Cuenca del Río Guadalquivir. Diferencia entre postas de primer nivel, centros de segundo nivel y hospitales de tercer nivel. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_estsalud_4e2133f1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_estsalud_4e2133f1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_estsalud_4e2133f1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-64.981583, -22.000428, -64.439, -21.342]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_estsalud_4e2133f1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_estsalud_4e2133f1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_estsalud_4e2133f1`).
[^metadata]: Metadatos de geonode:cguadalquivir_estsalud_4e2133f1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_estsalud_4e2133f1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_estsalud_4e2133f1/datapackage.json`).
