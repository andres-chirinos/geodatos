---
type: "Dataset"
title: "Subestaciones eléctricas de Bolivia (2020)"
description: "Distribución espacial de subestaciones eléctricas en el territorio nacional, instalaciones destinadas a derivar circuitos de potencia y a modificar y establecer los niveles de tensión de cada infraestructura eléctrica, facilitando el transporte y distribución de la energía eléctrica de cada región,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_2020_3f0ea2f1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_2020_3f0ea2f1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_2020_3f0ea2f1/metadata.json"
    title: "Metadatos de geonode:subestaciones_2020_3f0ea2f1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_2020_3f0ea2f1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones eléctricas de Bolivia (2020)"
    alt_label:
      - "geonode:subestaciones_2020_3f0ea2f1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_2020_3f0ea2f1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_2020_3f0ea2f1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24038
      sha256: "6d9f79145d3d84cf7c2b6d50f6320f20f7bec4c72538760ab46be4dcdcb34440"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_2020_3f0ea2f1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 129678
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_2020_3f0ea2f1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35102
      sha256: "eb9452acfef2b77c2af09a4e2c6c523a6cbef4a7631fe2460e3a76f7a18ffff6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_2020_3f0ea2f1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_2020_3f0ea2f1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_2020_3f0ea2f1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.721375, -60.968208, -14.339334]
---

# Subestaciones eléctricas de Bolivia (2020)

Distribución espacial de subestaciones eléctricas en el territorio nacional, instalaciones destinadas a derivar circuitos de potencia y a modificar y establecer los niveles de tensión de cada infraestructura eléctrica, facilitando el transporte y distribución de la energía eléctrica de cada región, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización de Electricidad y Tecnología Nuclear (AETN) con datos actualizados a marzo de 2020.

## Ficha técnica

- **Capa original:** `geonode:subestaciones_2020_3f0ea2f1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_2020_3f0ea2f1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_2020_3f0ea2f1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 217
- **Extensión WGS84:** `[-69.034084, -22.721375, -60.968208, -14.339334]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_2020_3f0ea2f1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_2020_3f0ea2f1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_2020_3f0ea2f1`).
[^metadata]: Metadatos de geonode:subestaciones_2020_3f0ea2f1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_2020_3f0ea2f1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_2020_3f0ea2f1/datapackage.json`).
