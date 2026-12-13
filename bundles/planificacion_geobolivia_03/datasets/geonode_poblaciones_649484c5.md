---
type: "Dataset"
title: "Localización de poblaciones del Estado Plurinacional de Bolivia (2016)"
description: "Localización de los centros poblados en el territorio nacional. Elaborado y actualizado por el Instituto Nacional de Estadistica y consensuado con la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_649484c5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_649484c5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_649484c5/metadata.json"
    title: "Metadatos de geonode:poblaciones_649484c5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_649484c5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de poblaciones del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:poblaciones_649484c5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_649484c5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_649484c5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1811849
      sha256: "23fe67f8d7c691a26f1fb41883beacd4122bff40e18543de57b9182a5ad3569b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_649484c5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11520206
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_649484c5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 745615
      sha256: "b3a9b31d511bd0cac7426e6a501294c0574d68909f2902d1dd162b6dd359d009"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_649484c5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_649484c5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_649484c5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604209, -22.851619, -57.564322, -9.678153]
---

# Localización de poblaciones del Estado Plurinacional de Bolivia (2016)

Localización de los centros poblados en el territorio nacional. Elaborado y actualizado por el Instituto Nacional de Estadistica y consensuado con la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia.

## Ficha técnica

- **Capa original:** `geonode:poblaciones_649484c5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_649484c5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_649484c5)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23891
- **Extensión WGS84:** `[-69.604209, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_649484c5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_649484c5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_649484c5`).
[^metadata]: Metadatos de geonode:poblaciones_649484c5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_649484c5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_649484c5/datapackage.json`).
