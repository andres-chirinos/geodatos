---
type: "Dataset"
title: "Viviendas Concluidas por Departamento gestión 2018, Bolivia"
description: "Información geoespacial que identifica un total de 23.031 viviendas concluidas por departamento en la gestión 2018, en el territorio nacional, mejorando la calidad de vida de la población boliviana. Las soluciones habitacionales son: La Paz 5.021, Santa Cruz 4.185, Cochabamba 4.073, Potosi 2.559, O…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_aev_2018_1c72d9c3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_aev_2018_1c72d9c3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_aev_2018_1c72d9c3/metadata.json"
    title: "Metadatos de geonode:viviendas_dpto_aev_2018_1c72d9c3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_aev_2018_1c72d9c3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viviendas Concluidas por Departamento gestión 2018, Bolivia"
    alt_label:
      - "geonode:viviendas_dpto_aev_2018_1c72d9c3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_aev_2018_1c72d9c3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_aev_2018_1c72d9c3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2836913
      sha256: "933a974bd79a7991ee3f19266e46b6589358a9f1388aa4a98d28ce6608ecbb2c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_aev_2018_1c72d9c3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084363
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_aev_2018_1c72d9c3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 453746
      sha256: "3d7355f046e7f4ec4b0c77e5296422cf4ae2d2ac24e6f579f7b1db37f2e7c10a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_aev_2018_1c72d9c3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_aev_2018_1c72d9c3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_aev_2018_1c72d9c3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Viviendas Concluidas por Departamento gestión 2018, Bolivia

Información geoespacial que identifica un total de 23.031 viviendas concluidas por departamento en la gestión 2018, en el territorio nacional, mejorando la calidad de vida de la población boliviana. Las soluciones habitacionales son: La Paz 5.021, Santa Cruz 4.185, Cochabamba 4.073, Potosi 2.559, Oruro 1.928, Chuquisaca 1.790, Tarija 1.376, Beni 1.096 y Pando 1.003. Dato de la Agencia Estatal de Viviendas a diciembre 2018.

## Ficha técnica

- **Capa original:** `geonode:viviendas_dpto_aev_2018_1c72d9c3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_aev_2018_1c72d9c3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_aev_2018_1c72d9c3)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_aev_2018_1c72d9c3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_aev_2018_1c72d9c3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_aev_2018_1c72d9c3`).
[^metadata]: Metadatos de geonode:viviendas_dpto_aev_2018_1c72d9c3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_aev_2018_1c72d9c3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_aev_2018_1c72d9c3/datapackage.json`).
