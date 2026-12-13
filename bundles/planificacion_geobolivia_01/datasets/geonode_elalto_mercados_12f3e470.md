---
type: "Dataset"
title: "Mercados del Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y características de los Mercados del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19Sur a escala 1:1000, obtenida a través de relevamiento de campo. Información del Altas Geográfico del Municipio de El Alto presentado el…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mercados_12f3e470"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_mercados_12f3e470)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mercados_12f3e470/metadata.json"
    title: "Metadatos de geonode:elalto_mercados_12f3e470 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mercados_12f3e470/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mercados del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_mercados_12f3e470"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_mercados_12f3e470"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mercados_12f3e470/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13659
      sha256: "b8d4262125ec17d5f704123ed80e8d63f017b06ae5ce197ef7bde8d50c8bd579"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mercados_12f3e470/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33872
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mercados_12f3e470/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24980
      sha256: "add5b8ae25f1f07ea791e63545bd9cbdade233fce51f2fe5098cc89884328397"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mercados_12f3e470/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mercados_12f3e470/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mercados_12f3e470/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.247486, -16.564465, -68.150431, -16.472742]
---

# Mercados del Municipio El Alto (2015)

La información geográfica muestra la ubicación y características de los Mercados del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19Sur a escala 1:1000, obtenida a través de relevamiento de campo. Información del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_mercados_12f3e470`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_mercados_12f3e470`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mercados_12f3e470)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-68.247486, -16.564465, -68.150431, -16.472742]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mercados_12f3e470/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_mercados_12f3e470) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mercados_12f3e470`).
[^metadata]: Metadatos de geonode:elalto_mercados_12f3e470 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mercados_12f3e470/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mercados_12f3e470/datapackage.json`).
