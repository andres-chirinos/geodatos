---
type: "Dataset"
title: "Producción de Isaño en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, los Valles Cerrados, el Altiplano Norte y Altiplano Central del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen en 3 áreas, el área principal se ubica en el…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_izan_o_fa854280"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_izan_o_fa854280)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_izan_o_fa854280/metadata.json"
    title: "Metadatos de geonode:izan_o_fa854280 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_izan_o_fa854280/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Isaño en el Departamento de La Paz"
    alt_label:
      - "geonode:izan_o_fa854280"
      - "geodatosbolivia_planificacion_geobolivia_geonode_izan_o_fa854280"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_izan_o_fa854280/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 768209
      sha256: "0c2cd83bf20c1e4f82512679ae04e2f85153fe8b839f38549aa0ebfadcdb88e8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_izan_o_fa854280/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1698334
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_izan_o_fa854280/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 150217
      sha256: "a55bc8b282125fea66f6e3a58ac231761013878b6bbfcc289eeecc4efd103316"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_izan_o_fa854280/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_izan_o_fa854280/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_izan_o_fa854280/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.364394, -17.63193, -66.732113, -14.497991]
---

# Producción de Isaño en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, los Valles Cerrados, el Altiplano Norte y Altiplano Central del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen en 3 áreas, el área principal se ubica en el Altiplano Norte, una segunda área se ubica hacia el nor-oeste de la zona de los Yungas del Norte y la tercera ubicada en el Altiplano Central, del centro hacia el nor-este. En la producción del cultivo de isaño 11 municipios son los que tienen mayor producción, el municipio de La Paz es el mayor productor a nivel departamental llegando al 10% de la producción total.

## Ficha técnica

- **Capa original:** `geonode:izan_o_fa854280`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_izan_o_fa854280`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_izan_o_fa854280)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-69.364394, -17.63193, -66.732113, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_izan_o_fa854280/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_izan_o_fa854280) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_izan_o_fa854280`).
[^metadata]: Metadatos de geonode:izan_o_fa854280 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_izan_o_fa854280/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_izan_o_fa854280/datapackage.json`).
