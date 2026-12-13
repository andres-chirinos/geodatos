---
type: "Dataset"
title: "Riesgo sequia sicasica"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_sicasica_ab2b355c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_sicasica_ab2b355c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_sicasica_ab2b355c/metadata.json"
    title: "Metadatos de geonode:riesgo_sequia_sicasica_ab2b355c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_sicasica_ab2b355c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo sequia sicasica"
    alt_label:
      - "geonode:riesgo_sequia_sicasica_ab2b355c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_sicasica_ab2b355c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_sicasica_ab2b355c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25603
      sha256: "c216f46ba1c168f13ed09998fabb9c4ab13651c740af0c0feb96e06be5d8c3a8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_sicasica_ab2b355c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55181
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_sicasica_ab2b355c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30734
      sha256: "3964e2d6bf3726d919ad76de03119faadb6b2339e7a9cbc40582d12f6c3761e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_sicasica_ab2b355c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_sicasica_ab2b355c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_sicasica_ab2b355c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.922056, -17.589804, -67.37238, -17.097714]
---

# Riesgo sequia sicasica

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:riesgo_sequia_sicasica_ab2b355c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_sicasica_ab2b355c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_sicasica_ab2b355c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-67.922056, -17.589804, -67.37238, -17.097714]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_sicasica_ab2b355c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_sicasica_ab2b355c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_sicasica_ab2b355c`).
[^metadata]: Metadatos de geonode:riesgo_sequia_sicasica_ab2b355c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_sicasica_ab2b355c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_sicasica_ab2b355c/datapackage.json`).
