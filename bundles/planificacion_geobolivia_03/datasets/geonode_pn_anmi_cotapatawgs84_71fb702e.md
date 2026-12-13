---
type: "Dataset"
title: "Parque Nacional y área Natural de Manejo Integrado Cotapata"
description: "Información geoespacial de las características del Parque Nacional y Área Natural de Manejo Integrado Cotapata. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pn_anmi_cotapatawgs84_71fb702e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pn_anmi_cotapatawgs84_71fb702e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pn_anmi_cotapatawgs84_71fb702e/metadata.json"
    title: "Metadatos de geonode:pn_anmi_cotapatawgs84_71fb702e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pn_anmi_cotapatawgs84_71fb702e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parque Nacional y área Natural de Manejo Integrado Cotapata"
    alt_label:
      - "geonode:pn_anmi_cotapatawgs84_71fb702e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pn_anmi_cotapatawgs84_71fb702e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pn_anmi_cotapatawgs84_71fb702e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20815
      sha256: "5a068d7ff201bceba1681a0a007ad7bdf5e1c818e10555f73ea43f3bc75f4440"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pn_anmi_cotapatawgs84_71fb702e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49390
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pn_anmi_cotapatawgs84_71fb702e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38710
      sha256: "ffa8542ea6b231804695bed6ae199506ecc8b3535417ea00d69e4685bfe2a13d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pn_anmi_cotapatawgs84_71fb702e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pn_anmi_cotapatawgs84_71fb702e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pn_anmi_cotapatawgs84_71fb702e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.093651, -16.333323, -67.75013, -16.091838]
---

# Parque Nacional y área Natural de Manejo Integrado Cotapata

Información geoespacial de las características del Parque Nacional y Área Natural de Manejo Integrado Cotapata. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:pn_anmi_cotapatawgs84_71fb702e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pn_anmi_cotapatawgs84_71fb702e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pn_anmi_cotapatawgs84_71fb702e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.093651, -16.333323, -67.75013, -16.091838]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pn_anmi_cotapatawgs84_71fb702e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pn_anmi_cotapatawgs84_71fb702e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pn_anmi_cotapatawgs84_71fb702e`).
[^metadata]: Metadatos de geonode:pn_anmi_cotapatawgs84_71fb702e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pn_anmi_cotapatawgs84_71fb702e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pn_anmi_cotapatawgs84_71fb702e/datapackage.json`).
