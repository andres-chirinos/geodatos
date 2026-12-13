---
type: "Dataset"
title: "Falla Inversa en el Municipio de La Paz (2013)"
description: "Información geoespacial sobre la identificación de fallas inversas (un tipo de falla formada cuando el bloque de falla a lo largo del labio alto se desplaza en forma ascendente, a lo largo de una superficie de falla, respecto del labio bajo. Dicho movimiento puede producirse en zonas en las que la…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_falla_inversawgs84_62653991"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_falla_inversawgs84_62653991)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_falla_inversawgs84_62653991/metadata.json"
    title: "Metadatos de geonode:falla_inversawgs84_62653991 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_falla_inversawgs84_62653991/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Falla Inversa en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:falla_inversawgs84_62653991"
      - "geodatosbolivia_planificacion_geobolivia_geonode_falla_inversawgs84_62653991"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_falla_inversawgs84_62653991/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4851
      sha256: "3d0a87cc172cd6c645710193b3de1f6973a58e0b35013c30f0317af02daf5e49"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_falla_inversawgs84_62653991/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6591
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_falla_inversawgs84_62653991/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18321
      sha256: "6f9fac350a77179a8feb83e6fe6e3ee26bf854b9e7c3eb8a27df8921ec07cfe5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_falla_inversawgs84_62653991/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_falla_inversawgs84_62653991/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_falla_inversawgs84_62653991/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.114335, -16.562565, -68.03347, -16.544216]
---

# Falla Inversa en el Municipio de La Paz (2013)

Información geoespacial sobre la identificación de fallas inversas (un tipo de falla formada cuando el bloque de falla a lo largo del labio alto se desplaza en forma ascendente, a lo largo de una superficie de falla, respecto del labio bajo. Dicho movimiento puede producirse en zonas en las que la corteza terrestre se encuentra comprimida), en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:falla_inversawgs84_62653991`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_falla_inversawgs84_62653991`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_falla_inversawgs84_62653991)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.114335, -16.562565, -68.03347, -16.544216]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_falla_inversawgs84_62653991/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_falla_inversawgs84_62653991) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_falla_inversawgs84_62653991`).
[^metadata]: Metadatos de geonode:falla_inversawgs84_62653991 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_falla_inversawgs84_62653991/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_falla_inversawgs84_62653991/datapackage.json`).
