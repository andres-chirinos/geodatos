---
type: "Dataset"
title: "Áreas de operación del sistema eléctrico (2023)"
description: "INFORMACIÓN GRÁFICA DE LAS ZONAS DE CONCESIÓN Y ZONAS PARA EL EJERCICIO DE LA ACTIVIDAD DE DISTRIBUCIÓN DE ENERGÍA ELÉCTRICA OTORGADA A EMPRESAS Y COOPERATIVAS CUYA DEMANDA DE ENERGÍA ES MAYOR A 2000 KV Y ÁREAS DE OPERACIÓN OTORGADA A EMPRESAS Y COOPERATIVAS CON DEMANDA MENOR A 2000 KV, PROYECCIÓN…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_5838de8b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_5838de8b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_5838de8b/metadata.json"
    title: "Metadatos de geonode:areas_operacion_5838de8b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_5838de8b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de operación del sistema eléctrico (2023)"
    alt_label:
      - "geonode:areas_operacion_5838de8b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_5838de8b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_5838de8b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4242933
      sha256: "72c8d66427cd80393fe9a08a919c0df1e1528432aa5a57e53add03270d0dc8eb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_5838de8b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9625500
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_5838de8b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1281258
      sha256: "8c1ef9946d7c35927f2ff7cafc15341636096e84ce123318eb0b5045416cf085"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_5838de8b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_5838de8b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_5838de8b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.614717, -22.870322, -57.703634, -10.51953]
---

# Áreas de operación del sistema eléctrico (2023)

INFORMACIÓN GRÁFICA DE LAS ZONAS DE CONCESIÓN Y ZONAS PARA EL EJERCICIO DE LA ACTIVIDAD DE DISTRIBUCIÓN DE ENERGÍA ELÉCTRICA OTORGADA A EMPRESAS Y COOPERATIVAS CUYA DEMANDA DE ENERGÍA ES MAYOR A 2000 KV Y ÁREAS DE OPERACIÓN OTORGADA A EMPRESAS Y COOPERATIVAS CON DEMANDA MENOR A 2000 KV, PROYECCIÓN GEOGRÁFICA, BOLIVIA ZONAS DE CONCESIÓN Y ZONAS PARA EL EJERCICIO DE LA ACTIVIDAD DE DISTRIBUCIÓN DE ENERGIA ELÉCTRICA, ÁREAS DE OPERACIÓN, GEOGRÁFICA, BOLIVIA. INFORMACIÓN ORIGINAL MANEJADA EN BASES DE DATOS GEOGRÁFICAS DE ESRI, EN ADMINISTRADOR DE BASE DE DATOS POSTGRESQL

## Ficha técnica

- **Capa original:** `geonode:areas_operacion_5838de8b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_5838de8b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_5838de8b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 206
- **Extensión WGS84:** `[-69.614717, -22.870322, -57.703634, -10.51953]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_5838de8b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_5838de8b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_5838de8b`).
[^metadata]: Metadatos de geonode:areas_operacion_5838de8b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_5838de8b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_5838de8b/datapackage.json`).
