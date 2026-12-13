---
type: "Dataset"
title: "Riesgo sequia callapa"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_callapa_3f5a8b3f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_callapa_3f5a8b3f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_callapa_3f5a8b3f/metadata.json"
    title: "Metadatos de geonode:riesgo_sequia_callapa_3f5a8b3f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_callapa_3f5a8b3f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo sequia callapa"
    alt_label:
      - "geonode:riesgo_sequia_callapa_3f5a8b3f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_callapa_3f5a8b3f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_callapa_3f5a8b3f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 97896
      sha256: "be5c8c0d49e4a39c66b8d0e744d897b5cb2c2e1a42cbeba96d8e3593aabc93ad"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_callapa_3f5a8b3f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 371079
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_callapa_3f5a8b3f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 78235
      sha256: "e7fbc0cd6ba883f0f35ea2cc34790f3938eda2f94880cade8828dd4005a47778"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_callapa_3f5a8b3f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_callapa_3f5a8b3f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_callapa_3f5a8b3f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.558759, -17.618812, -68.153116, -17.194187]
---

# Riesgo sequia callapa

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:riesgo_sequia_callapa_3f5a8b3f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_callapa_3f5a8b3f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_callapa_3f5a8b3f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.558759, -17.618812, -68.153116, -17.194187]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_callapa_3f5a8b3f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_callapa_3f5a8b3f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_callapa_3f5a8b3f`).
[^metadata]: Metadatos de geonode:riesgo_sequia_callapa_3f5a8b3f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_callapa_3f5a8b3f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_callapa_3f5a8b3f/datapackage.json`).
