---
type: "Dataset"
title: "Ríos Santa Rosa"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_santarosa_d665518a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_santarosa_d665518a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_santarosa_d665518a/metadata.json"
    title: "Metadatos de geonode:rios_santarosa_d665518a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_santarosa_d665518a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos Santa Rosa"
    alt_label:
      - "geonode:rios_santarosa_d665518a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rios_santarosa_d665518a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_santarosa_d665518a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13589
      sha256: "1f89127eb805bc7dbbb365f7ea5dbf84434eb698cf1cd5bd48d98b47394c59bd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_santarosa_d665518a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28072
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_santarosa_d665518a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25208
      sha256: "084a1d1153a6e2380d2213ac870b8d76beaeb787af5dc5e0b2740dfc98bfc383"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_santarosa_d665518a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_santarosa_d665518a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_santarosa_d665518a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.33505, -16.856759, -63.318326, -16.0187]
---

# Ríos Santa Rosa

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:rios_santarosa_d665518a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rios_santarosa_d665518a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_santarosa_d665518a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-64.33505, -16.856759, -63.318326, -16.0187]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_santarosa_d665518a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_santarosa_d665518a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_santarosa_d665518a`).
[^metadata]: Metadatos de geonode:rios_santarosa_d665518a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_santarosa_d665518a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_santarosa_d665518a/datapackage.json`).
