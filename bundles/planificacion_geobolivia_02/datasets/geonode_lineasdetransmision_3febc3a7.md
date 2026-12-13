---
type: "Dataset"
title: "Líneas de transmisión de energia en Bolivia (2002)"
description: "Información geoespacial de la distribución espacial de las lineas de transmisión de energía de alta y media tensión, las capitales de departamento Oruro, Cochabamba y Santa Cruz están conectadas por líneas de alta tensión de 230 Kw, las demás capitales cuentan unicamente con lineas de alta tensión…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineasdetransmision_3febc3a7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineasdetransmision_3febc3a7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineasdetransmision_3febc3a7/metadata.json"
    title: "Metadatos de geonode:lineasdetransmision_3febc3a7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineasdetransmision_3febc3a7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de transmisión de energia en Bolivia (2002)"
    alt_label:
      - "geonode:lineasdetransmision_3febc3a7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lineasdetransmision_3febc3a7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineasdetransmision_3febc3a7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6813
      sha256: "5ee141caee56fe99b878e0cfb319e5ed3d26ffb19ec5bebf81eb8a614ce06c2d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineasdetransmision_3febc3a7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17445
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineasdetransmision_3febc3a7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28315
      sha256: "f958f9a886d2026958d94be719db36193c49434e394d8285f9db3f4f002b8683"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineasdetransmision_3febc3a7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineasdetransmision_3febc3a7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineasdetransmision_3febc3a7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.153336, -21.938486, -62.976732, -14.880156]
---

# Líneas de transmisión de energia en Bolivia (2002)

Información geoespacial de la distribución espacial de las lineas de transmisión de energía de alta y media tensión, las capitales de departamento Oruro, Cochabamba y Santa Cruz están conectadas por líneas de alta tensión de 230 Kw, las demás capitales cuentan unicamente con lineas de alta tensión de 115 Kw o de media tensión de 69 Kw. Elaborada por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:lineasdetransmision_3febc3a7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lineasdetransmision_3febc3a7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineasdetransmision_3febc3a7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 51
- **Extensión WGS84:** `[-69.153336, -21.938486, -62.976732, -14.880156]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineasdetransmision_3febc3a7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineasdetransmision_3febc3a7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineasdetransmision_3febc3a7`).
[^metadata]: Metadatos de geonode:lineasdetransmision_3febc3a7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineasdetransmision_3febc3a7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineasdetransmision_3febc3a7/datapackage.json`).
