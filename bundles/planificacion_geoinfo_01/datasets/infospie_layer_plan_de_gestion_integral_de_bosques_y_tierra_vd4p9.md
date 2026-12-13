---
type: "Dataset"
title: "Plan de Gestión Integral de Bosques y Tierra"
description: "El mapa presenta información del Plan de Gestión Integral de Bosques y Tierra, el cual promueve el desarrollo local de las comunidades mediante el uso y aprovechamiento de los componentes de la Madre Tierra."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_gestion_integral_de_bosque_d111bb32708d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_gestion_integral_de_bosque_d111bb32708d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9/metadata.json"
    title: "Metadatos de infospie:layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de Gestión Integral de Bosques y Tierra"
    alt_label:
      - "infospie:layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_gestion_integral_de_bosque_d111bb32708d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_gestion_integral_de_bosque_d111bb32708d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1310335
      sha256: "ecede7fe539de588ce1b7392ebe6fb29d9b33cc6cc8eff13f5c339e4cf7b988a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_gestion_integral_de_bosque_d111bb32708d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2858788
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_gestion_integral_de_bosque_d111bb32708d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76307
      sha256: "890e3b0ee963602753eb1f34018c1d60fcf558c2a0ed82f8798c0152d6717d78"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.35486, -22.16486, -59.38269, -10.554919]
---

# Plan de Gestión Integral de Bosques y Tierra

El mapa presenta información del Plan de Gestión Integral de Bosques y Tierra, el cual promueve el desarrollo local de las comunidades mediante el uso y aprovechamiento de los componentes de la Madre Tierra.

## Ficha técnica

- **Capa original:** `infospie:layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_gestion_integral_de_bosque_d111bb32708d`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_gestion_integral_de_bosque_d111bb32708d)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-69.35486, -22.16486, -59.38269, -10.554919]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_gestion_integral_de_bosque_d111bb32708d) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_gestion_integral_de_bosque_d111bb32708d`).
[^metadata]: Metadatos de infospie:layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_gestion_integral_de_bosques_y_tierra_vd4p9/datapackage.json`).
