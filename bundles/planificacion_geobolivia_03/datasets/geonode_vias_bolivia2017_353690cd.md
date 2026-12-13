---
type: "Dataset"
title: "Ubicación de Retenes de Peaje y Pesaje en Bolivia (2017)"
description: "Información geoespacial de las ubicaciones de las estaciones de Peaje y Pesos y Dimensiones (Pesaje) que se encuentran actualmente en funcionamiento en Bolivia al mes Marzo 2017. Muestra también el sistema de cobro en cada estación."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2017_353690cd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2017_353690cd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2017_353690cd/metadata.json"
    title: "Metadatos de geonode:vias_bolivia2017_353690cd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2017_353690cd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de Retenes de Peaje y Pesaje en Bolivia (2017)"
    alt_label:
      - "geonode:vias_bolivia2017_353690cd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2017_353690cd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2017_353690cd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10989
      sha256: "7d9b7ce4f07ab8d97dd16a64728123897c55977e1527760c24f1604cb5ce8299"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2017_353690cd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43009
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2017_353690cd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31999
      sha256: "8839a1cd7a283682786d6b4de1ce87472d6810c12d46fb102b23a815725a0bc0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2017_353690cd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2017_353690cd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2017_353690cd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.005334, -22.726211, -57.880514, -11.010624]
---

# Ubicación de Retenes de Peaje y Pesaje en Bolivia (2017)

Información geoespacial de las ubicaciones de las estaciones de Peaje y Pesos y Dimensiones (Pesaje) que se encuentran actualmente en funcionamiento en Bolivia al mes Marzo 2017. Muestra también el sistema de cobro en cada estación.

## Ficha técnica

- **Capa original:** `geonode:vias_bolivia2017_353690cd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2017_353690cd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2017_353690cd)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 136
- **Extensión WGS84:** `[-69.005334, -22.726211, -57.880514, -11.010624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2017_353690cd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2017_353690cd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2017_353690cd`).
[^metadata]: Metadatos de geonode:vias_bolivia2017_353690cd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2017_353690cd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2017_353690cd/datapackage.json`).
