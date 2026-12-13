---
type: "Dataset"
title: "Límites Provinciales de Bolivia"
description: "Información geoespacial sobre los límites provinciales de cada departamento de Bolivia, elaborado por el SUNIT,"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_provinciales_91882afd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limites_provinciales_91882afd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_provinciales_91882afd/metadata.json"
    title: "Metadatos de geonode:limites_provinciales_91882afd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_provinciales_91882afd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límites Provinciales de Bolivia"
    alt_label:
      - "geonode:limites_provinciales_91882afd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_limites_provinciales_91882afd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_provinciales_91882afd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5421460
      sha256: "a9ff18d903b1d4ccb4ed422c3c41a7a56032698350a2e5959da5711eafa94995"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_provinciales_91882afd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16620026
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_provinciales_91882afd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 899311
      sha256: "d5fa3412bf0ec76a91276b782b1569e7169a1ea1e71fd11db4e2771a64e5678d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_provinciales_91882afd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_provinciales_91882afd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_provinciales_91882afd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Límites Provinciales de Bolivia

Información geoespacial sobre los límites provinciales de cada departamento de Bolivia, elaborado por el SUNIT,

## Ficha técnica

- **Capa original:** `geonode:limites_provinciales_91882afd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_limites_provinciales_91882afd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_provinciales_91882afd)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 112
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_provinciales_91882afd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limites_provinciales_91882afd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_provinciales_91882afd`).
[^metadata]: Metadatos de geonode:limites_provinciales_91882afd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_provinciales_91882afd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_provinciales_91882afd/datapackage.json`).
