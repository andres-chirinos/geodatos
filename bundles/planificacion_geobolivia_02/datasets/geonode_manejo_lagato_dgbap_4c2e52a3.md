---
type: "Dataset"
title: "Manejo lagato dgbap"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manejo_lagato_dgbap_4c2e52a3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manejo_lagato_dgbap_4c2e52a3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manejo_lagato_dgbap_4c2e52a3/metadata.json"
    title: "Metadatos de geonode:manejo_lagato_dgbap_4c2e52a3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manejo_lagato_dgbap_4c2e52a3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Manejo lagato dgbap"
    alt_label:
      - "geonode:manejo_lagato_dgbap_4c2e52a3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_manejo_lagato_dgbap_4c2e52a3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manejo_lagato_dgbap_4c2e52a3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 562470
      sha256: "990fa1f00f41a0bb883fcd9c8a01551f00aef4b15062a2b97f4a4b1ae977578b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manejo_lagato_dgbap_4c2e52a3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1110794
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manejo_lagato_dgbap_4c2e52a3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46899
      sha256: "c891849d173dbafb90a0a6caf6741eec78e0008e0feb974c58848f2a4a63d77c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manejo_lagato_dgbap_4c2e52a3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manejo_lagato_dgbap_4c2e52a3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manejo_lagato_dgbap_4c2e52a3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.653499, -17.774854, -57.717975, -12.163004]
---

# Manejo lagato dgbap

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:manejo_lagato_dgbap_4c2e52a3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_manejo_lagato_dgbap_4c2e52a3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manejo_lagato_dgbap_4c2e52a3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-67.653499, -17.774854, -57.717975, -12.163004]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manejo_lagato_dgbap_4c2e52a3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manejo_lagato_dgbap_4c2e52a3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manejo_lagato_dgbap_4c2e52a3`).
[^metadata]: Metadatos de geonode:manejo_lagato_dgbap_4c2e52a3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manejo_lagato_dgbap_4c2e52a3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manejo_lagato_dgbap_4c2e52a3/datapackage.json`).
