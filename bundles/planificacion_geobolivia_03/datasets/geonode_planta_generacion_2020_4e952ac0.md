---
type: "Dataset"
title: "Plantas de generación eléctrica Bolivia (2020)"
description: "Distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petróleo, a escala 1:4.500.000. Elabo…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2020_4e952ac0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2020_4e952ac0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2020_4e952ac0/metadata.json"
    title: "Metadatos de geonode:planta_generacion_2020_4e952ac0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2020_4e952ac0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas de generación eléctrica Bolivia (2020)"
    alt_label:
      - "geonode:planta_generacion_2020_4e952ac0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2020_4e952ac0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2020_4e952ac0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13244
      sha256: "982376d432c547411c51157fd1262206058e93cd461e29dd9d83a7514f074f22"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2020_4e952ac0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47412
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2020_4e952ac0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25822
      sha256: "a182e98eb3cd5718884c6e503ed58cf4be2d8c6c0b39c7a20250bde5d5de2c97"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2020_4e952ac0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2020_4e952ac0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2020_4e952ac0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.770856, -22.726243, -57.748415, -10.536779]
---

# Plantas de generación eléctrica Bolivia (2020)

Distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petróleo, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización y Tecnología Nuclear (AETN) con datos actualizados a marzo de 2020.

## Ficha técnica

- **Capa original:** `geonode:planta_generacion_2020_4e952ac0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2020_4e952ac0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2020_4e952ac0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-68.770856, -22.726243, -57.748415, -10.536779]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2020_4e952ac0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2020_4e952ac0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2020_4e952ac0`).
[^metadata]: Metadatos de geonode:planta_generacion_2020_4e952ac0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2020_4e952ac0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2020_4e952ac0/datapackage.json`).
