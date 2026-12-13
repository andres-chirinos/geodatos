---
type: "Dataset"
title: "Hidrografía - GAM Tupiza"
description: "Información Geográfica de la hidrografía que se encuentra en el Área Protegida Municipal (APM) \"Eco Parque Encantado - Monumento Natural\" en el municipio de Tupiza del departamento de Potosí"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuenca_tupiza_3d5945e1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuenca_tupiza_3d5945e1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuenca_tupiza_3d5945e1/metadata.json"
    title: "Metadatos de geonode:mmaya_cuenca_tupiza_3d5945e1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuenca_tupiza_3d5945e1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hidrografía - GAM Tupiza"
    alt_label:
      - "geonode:mmaya_cuenca_tupiza_3d5945e1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuenca_tupiza_3d5945e1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuenca_tupiza_3d5945e1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 242848
      sha256: "ed769409aafe5b552f3f0bff5528a1967e29d994f7bf4bf4aaa744439408da07"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuenca_tupiza_3d5945e1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 551800
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuenca_tupiza_3d5945e1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60447
      sha256: "963e8d4bc5148ee9195307c32ef727b1c918f594b0d4a3974c05ac97e1f7df1b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuenca_tupiza_3d5945e1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuenca_tupiza_3d5945e1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuenca_tupiza_3d5945e1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.797612, -21.539496, -65.700171, -21.409141]
---

# Hidrografía - GAM Tupiza

Información Geográfica de la hidrografía que se encuentra en el Área Protegida Municipal (APM) "Eco Parque Encantado - Monumento Natural" en el municipio de Tupiza del departamento de Potosí

## Ficha técnica

- **Capa original:** `geonode:mmaya_cuenca_tupiza_3d5945e1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuenca_tupiza_3d5945e1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuenca_tupiza_3d5945e1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 96
- **Extensión WGS84:** `[-65.797612, -21.539496, -65.700171, -21.409141]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuenca_tupiza_3d5945e1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuenca_tupiza_3d5945e1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuenca_tupiza_3d5945e1`).
[^metadata]: Metadatos de geonode:mmaya_cuenca_tupiza_3d5945e1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuenca_tupiza_3d5945e1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuenca_tupiza_3d5945e1/datapackage.json`).
