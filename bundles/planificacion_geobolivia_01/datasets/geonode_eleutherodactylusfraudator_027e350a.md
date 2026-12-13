---
type: "Dataset"
title: "Eleutherodactylusfraudator"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusfraudator_027e350a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusfraudator_027e350a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusfraudator_027e350a/metadata.json"
    title: "Metadatos de geonode:eleutherodactylusfraudator_027e350a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusfraudator_027e350a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Eleutherodactylusfraudator"
    alt_label:
      - "geonode:eleutherodactylusfraudator_027e350a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusfraudator_027e350a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusfraudator_027e350a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9121
      sha256: "5854086072c481ba782fcede50e0e380b1339454388363337e1d1a51ceb1ad29"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusfraudator_027e350a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 187066
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusfraudator_027e350a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30536
      sha256: "a9057e1526e90a6e29855cbda76e762395c80f9d97e6e3b1fb4d6b7d6821ffee"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusfraudator_027e350a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusfraudator_027e350a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusfraudator_027e350a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.058327, -17.824998, -64.633327, -16.899998]
---

# Eleutherodactylusfraudator

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:eleutherodactylusfraudator_027e350a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusfraudator_027e350a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusfraudator_027e350a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 180
- **Extensión WGS84:** `[-66.058327, -17.824998, -64.633327, -16.899998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusfraudator_027e350a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusfraudator_027e350a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusfraudator_027e350a`).
[^metadata]: Metadatos de geonode:eleutherodactylusfraudator_027e350a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusfraudator_027e350a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusfraudator_027e350a/datapackage.json`).
