---
type: "Dataset"
title: "Viviendas Concluidas por Departamento gestión 2013, Bolivia"
description: "Información geoespacial que identifica un total de 1.394 viviendas concluidas por departamento en la gestión 2013 en el territorio nacional, el departamento de La Paz tiene el mayor número de viviendas concluidas, este proyecto mejora la calidad de vida de la población boliviana. Fuente Agencia Est…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2013_3a4a84f7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2013_3a4a84f7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2013_3a4a84f7/metadata.json"
    title: "Metadatos de geonode:viviendas_dpto2013_3a4a84f7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2013_3a4a84f7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viviendas Concluidas por Departamento gestión 2013, Bolivia"
    alt_label:
      - "geonode:viviendas_dpto2013_3a4a84f7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2013_3a4a84f7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2013_3a4a84f7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2836933
      sha256: "1960bcd7cfd5f5cdba30a1c5636a21eee97673a7d909c7544a2bc3d11f047ea1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2013_3a4a84f7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084365
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2013_3a4a84f7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 437900
      sha256: "a422c9ebfc94d0bc91906597953ae699228ad62a3fa44301b70b67ee90fd4728"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2013_3a4a84f7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2013_3a4a84f7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2013_3a4a84f7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Viviendas Concluidas por Departamento gestión 2013, Bolivia

Información geoespacial que identifica un total de 1.394 viviendas concluidas por departamento en la gestión 2013 en el territorio nacional, el departamento de La Paz tiene el mayor número de viviendas concluidas, este proyecto mejora la calidad de vida de la población boliviana. Fuente Agencia Estatal de Vivienda.

## Ficha técnica

- **Capa original:** `geonode:viviendas_dpto2013_3a4a84f7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2013_3a4a84f7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2013_3a4a84f7)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2013_3a4a84f7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2013_3a4a84f7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2013_3a4a84f7`).
[^metadata]: Metadatos de geonode:viviendas_dpto2013_3a4a84f7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2013_3a4a84f7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2013_3a4a84f7/datapackage.json`).
