---
type: "Dataset"
title: "Curvas de Nivel índice del Municipio de La Paz"
description: "Una curva de nivel es aquella línea que en un mapa une todos los puntos que tienen igualdad de condiciones y de altura. La información presenta datos de curvas de nivel indice que abarca el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Au…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_curvas_indicewgs84_86f7173c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_curvas_indicewgs84_86f7173c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_indicewgs84_86f7173c/metadata.json"
    title: "Metadatos de geonode:curvas_indicewgs84_86f7173c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_indicewgs84_86f7173c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Curvas de Nivel índice del Municipio de La Paz"
    alt_label:
      - "geonode:curvas_indicewgs84_86f7173c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_curvas_indicewgs84_86f7173c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_curvas_indicewgs84_86f7173c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17851250
      sha256: "3a651f60d61c4be31e41010489502f3c9b7cf3322d19b614df0e136254c5e3af"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_curvas_indicewgs84_86f7173c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43805686
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_curvas_indicewgs84_86f7173c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6590196
      sha256: "724e51b76f511072cab5f07a142b964bf9cefb259f11f27418f5a15dbb4ca411"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_indicewgs84_86f7173c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_indicewgs84_86f7173c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_indicewgs84_86f7173c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.369457, -16.67738, -67.487534, -15.733721]
---

# Curvas de Nivel índice del Municipio de La Paz

Una curva de nivel es aquella línea que en un mapa une todos los puntos que tienen igualdad de condiciones y de altura. La información presenta datos de curvas de nivel indice que abarca el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:curvas_indicewgs84_86f7173c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_curvas_indicewgs84_86f7173c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_curvas_indicewgs84_86f7173c)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3747
- **Extensión WGS84:** `[-68.369457, -16.67738, -67.487534, -15.733721]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_indicewgs84_86f7173c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_curvas_indicewgs84_86f7173c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_curvas_indicewgs84_86f7173c`).
[^metadata]: Metadatos de geonode:curvas_indicewgs84_86f7173c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_indicewgs84_86f7173c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvas_indicewgs84_86f7173c/datapackage.json`).
