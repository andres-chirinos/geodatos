---
type: "Dataset"
title: "Tasa de mortalidad infantil (por mil nacidos vivos) Bolivia (2001)"
description: "Información geoespacial que identifica a nivel municipal el número de defunciones de niños en una población de cada mil nacimientos vivos registrados en el territorio nacional. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como fuente la encuesta de demogra…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasademortalidadinfantilpormilnacidosv_830e5c8f2116"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasademortalidadinfantilpormilnacidosv_830e5c8f2116)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b/metadata.json"
    title: "Metadatos de geonode:tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de mortalidad infantil (por mil nacidos vivos) Bolivia (2001)"
    alt_label:
      - "geonode:tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tasademortalidadinfantilpormilnacidosv_830e5c8f2116"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasademortalidadinfantilpormilnacidosv_830e5c8f2116/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7587020
      sha256: "b464f4d927697cecd3fcc167d69466773aaed74234d50d87f503ed0e9afad5b9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasademortalidadinfantilpormilnacidosv_830e5c8f2116/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24567641
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasademortalidadinfantilpormilnacidosv_830e5c8f2116/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013814
      sha256: "202cb4ac8cf243c4cb54d012ca16651efb71f4b658cbdb97f179ca59597164d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Tasa de mortalidad infantil (por mil nacidos vivos) Bolivia (2001)

Información geoespacial que identifica a nivel municipal el número de defunciones de niños en una población de cada mil nacimientos vivos registrados en el territorio nacional. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como fuente la encuesta de demografía y salud del Instituto Nacional de Estadística del año 2001.

## Ficha técnica

- **Capa original:** `geonode:tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tasademortalidadinfantilpormilnacidosv_830e5c8f2116`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasademortalidadinfantilpormilnacidosv_830e5c8f2116)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasademortalidadinfantilpormilnacidosv_830e5c8f2116) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasademortalidadinfantilpormilnacidosv_830e5c8f2116`).
[^metadata]: Metadatos de geonode:tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasademortalidadinfantilpormilnacidosvivos2001_5fdfa10b/datapackage.json`).
