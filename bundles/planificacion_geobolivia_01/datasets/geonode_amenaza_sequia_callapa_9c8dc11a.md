---
type: "Dataset"
title: "Amenaza sequia callapa"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_callapa_9c8dc11a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_callapa_9c8dc11a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_callapa_9c8dc11a/metadata.json"
    title: "Metadatos de geonode:amenaza_sequia_callapa_9c8dc11a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_callapa_9c8dc11a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza sequia callapa"
    alt_label:
      - "geonode:amenaza_sequia_callapa_9c8dc11a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_callapa_9c8dc11a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_callapa_9c8dc11a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 137104
      sha256: "6680180f6967172925327c31500ca9200238fd0133b23b7a84a9163e36f7cc07"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_callapa_9c8dc11a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 367434
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_callapa_9c8dc11a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51482
      sha256: "b215b5939559cff00c94780237d13c9f13dab4dfe4c9353d486f187883e09b71"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_callapa_9c8dc11a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_callapa_9c8dc11a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_callapa_9c8dc11a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.558773, -17.618815, -68.153075, -17.194163]
---

# Amenaza sequia callapa

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:amenaza_sequia_callapa_9c8dc11a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_callapa_9c8dc11a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_callapa_9c8dc11a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.558773, -17.618815, -68.153075, -17.194163]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_callapa_9c8dc11a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_callapa_9c8dc11a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_callapa_9c8dc11a`).
[^metadata]: Metadatos de geonode:amenaza_sequia_callapa_9c8dc11a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_callapa_9c8dc11a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_callapa_9c8dc11a/datapackage.json`).
