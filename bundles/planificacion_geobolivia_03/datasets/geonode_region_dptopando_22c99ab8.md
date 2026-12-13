---
type: "Dataset"
title: "Regiones del Departamento de Pando (2013)"
description: "Información geoespacial de las 3 regiones que conforman el departamento de Pando, que son: Amazonia Madre de Dios, Amazonia Tahuamano y Amazonia Manuripi, información elaborada por el Ministerio de Desarrollo Productivo y Economía Plural el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_dptopando_22c99ab8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_dptopando_22c99ab8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_dptopando_22c99ab8/metadata.json"
    title: "Metadatos de geonode:region_dptopando_22c99ab8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_dptopando_22c99ab8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Regiones del Departamento de Pando (2013)"
    alt_label:
      - "geonode:region_dptopando_22c99ab8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_region_dptopando_22c99ab8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_dptopando_22c99ab8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 393864
      sha256: "1039359056913233895988331748c66ef20a0e59baa5e80884f0fe2e5129d2f7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_dptopando_22c99ab8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 935547
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_dptopando_22c99ab8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98058
      sha256: "8c455367cf8e2609d88b1562a72ebcd27b07419fb83b63288ef5d75f92638db1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_dptopando_22c99ab8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_dptopando_22c99ab8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_dptopando_22c99ab8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575683, -12.500926, -65.28752, -9.669758]
---

# Regiones del Departamento de Pando (2013)

Información geoespacial de las 3 regiones que conforman el departamento de Pando, que son: Amazonia Madre de Dios, Amazonia Tahuamano y Amazonia Manuripi, información elaborada por el Ministerio de Desarrollo Productivo y Economía Plural el año 2013.

## Ficha técnica

- **Capa original:** `geonode:region_dptopando_22c99ab8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_region_dptopando_22c99ab8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_dptopando_22c99ab8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.575683, -12.500926, -65.28752, -9.669758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_dptopando_22c99ab8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_dptopando_22c99ab8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_dptopando_22c99ab8`).
[^metadata]: Metadatos de geonode:region_dptopando_22c99ab8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_dptopando_22c99ab8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_dptopando_22c99ab8/datapackage.json`).
