---
type: "Dataset"
title: "Identificación de Viviendas Concluidas por Departamento gestión 2016, Bolivia"
description: "Información geoespacial de la identificación de un total de 14.760 viviendas concluidas por departamento en la gestión 2016, en el territorio nacional, lo que mejora la calidad de vida de la población boliviana. Dato obtenido de la página web de la Agencia Estatal de Viviendas en fecha 30 de noviem…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2016_4457f0c1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2016_4457f0c1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2016_4457f0c1/metadata.json"
    title: "Metadatos de geonode:viviendas_dpto2016_4457f0c1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2016_4457f0c1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Identificación de Viviendas Concluidas por Departamento gestión 2016, Bolivia"
    alt_label:
      - "geonode:viviendas_dpto2016_4457f0c1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2016_4457f0c1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2016_4457f0c1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2836937
      sha256: "eda5fb9d0073f6b2202454a2facefa0ee10a2e0b735a14d4ee0d0b724d2190a2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2016_4457f0c1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084370
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2016_4457f0c1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 439577
      sha256: "4bbf12ba3b91f04aacf7d7b47dde25adfa8d112161ecc890b4921eb18c5a6c30"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2016_4457f0c1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2016_4457f0c1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2016_4457f0c1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Identificación de Viviendas Concluidas por Departamento gestión 2016, Bolivia

Información geoespacial de la identificación de un total de 14.760 viviendas concluidas por departamento en la gestión 2016, en el territorio nacional, lo que mejora la calidad de vida de la población boliviana. Dato obtenido de la página web de la Agencia Estatal de Viviendas en fecha 30 de noviembre del 2017.

## Ficha técnica

- **Capa original:** `geonode:viviendas_dpto2016_4457f0c1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2016_4457f0c1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2016_4457f0c1)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2016_4457f0c1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2016_4457f0c1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2016_4457f0c1`).
[^metadata]: Metadatos de geonode:viviendas_dpto2016_4457f0c1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2016_4457f0c1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2016_4457f0c1/datapackage.json`).
