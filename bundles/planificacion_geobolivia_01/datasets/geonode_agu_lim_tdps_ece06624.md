---
type: "Dataset"
title: "Límite del Sistema TDPS"
description: "El límite del Sistema Hídrico Lago Titicaca, Río Desaguadero, Lago Poopó y Salar de Coipasa (Sistema TDPS), esta conformado por la cuenca endorreica de 145.253,12 km2,ubicada en el altiplano del Perú, Bolivia y Chile."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agu_lim_tdps_ece06624"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agu_lim_tdps_ece06624)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_lim_tdps_ece06624/metadata.json"
    title: "Metadatos de geonode:agu_lim_tdps_ece06624 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_lim_tdps_ece06624/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite del Sistema TDPS"
    alt_label:
      - "geonode:agu_lim_tdps_ece06624"
      - "geodatosbolivia_planificacion_geobolivia_geonode_agu_lim_tdps_ece06624"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agu_lim_tdps_ece06624/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3253700
      sha256: "9bc00ca46eb59f23943accb524ef1bd7e04300b9b51cda25b9927b3e5cf18618"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agu_lim_tdps_ece06624/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6485751
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agu_lim_tdps_ece06624/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 152081
      sha256: "5f1027f024ed78dd512ca7cf24e9b2877984754c308a3e6b45da6ff141842d77"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_lim_tdps_ece06624/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_lim_tdps_ece06624/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_lim_tdps_ece06624/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.118759, -20.231673, -66.344683, -14.057225]
---

# Límite del Sistema TDPS

El límite del Sistema Hídrico Lago Titicaca, Río Desaguadero, Lago Poopó y Salar de Coipasa (Sistema TDPS), esta conformado por la cuenca endorreica de 145.253,12 km2,ubicada en el altiplano del Perú, Bolivia y Chile.

## Ficha técnica

- **Capa original:** `geonode:agu_lim_tdps_ece06624`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_agu_lim_tdps_ece06624`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agu_lim_tdps_ece06624)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-71.118759, -20.231673, -66.344683, -14.057225]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_lim_tdps_ece06624/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agu_lim_tdps_ece06624) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agu_lim_tdps_ece06624`).
[^metadata]: Metadatos de geonode:agu_lim_tdps_ece06624 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_lim_tdps_ece06624/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_lim_tdps_ece06624/datapackage.json`).
