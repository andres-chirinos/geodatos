---
type: "Dataset"
title: "Uso actual de la tierra — Santa Rosa"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_santarosa_26be2f3d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_santarosa_26be2f3d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_santarosa_26be2f3d/metadata.json"
    title: "Metadatos de geonode:uso_actual_santarosa_26be2f3d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_santarosa_26be2f3d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Uso actual de la tierra — Santa Rosa"
    alt_label:
      - "geonode:uso_actual_santarosa_26be2f3d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_santarosa_26be2f3d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_santarosa_26be2f3d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 908757
      sha256: "8b88ca1eb9cc744cdde060366732a25b5d40ea4ab97b60eafa78015f7480f117"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_santarosa_26be2f3d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2927923
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_santarosa_26be2f3d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 489837
      sha256: "7b302d835e9ddaaadfc9f670ccc525bf9f6a712767d1f5dc78c7e3e9066680d6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_santarosa_26be2f3d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_santarosa_26be2f3d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_santarosa_26be2f3d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.524878, -17.198099, -63.352597, -15.950099]
---

# Uso actual de la tierra — Santa Rosa

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:uso_actual_santarosa_26be2f3d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_santarosa_26be2f3d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_santarosa_26be2f3d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-64.524878, -17.198099, -63.352597, -15.950099]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_santarosa_26be2f3d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_santarosa_26be2f3d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_santarosa_26be2f3d`).
[^metadata]: Metadatos de geonode:uso_actual_santarosa_26be2f3d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_santarosa_26be2f3d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_santarosa_26be2f3d/datapackage.json`).
