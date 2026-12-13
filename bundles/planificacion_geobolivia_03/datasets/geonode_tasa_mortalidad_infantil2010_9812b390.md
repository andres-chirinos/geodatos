---
type: "Dataset"
title: "Tasa de Mortalidad Infantil 2005-2010, Bolivia"
description: "Información del número de niños que fallecen antes de cumplir el primer año de vida, por cada 1.000 nacidos vivos durante un año determinado. Los departamentos con mayor tasa son: Oruro y Potosí. Elaborado con datos del Instituto Nacional de Estadística. Se usaron proyecciones de la Población por D…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_infantil2010_9812b390"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_infantil2010_9812b390)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_infantil2010_9812b390/metadata.json"
    title: "Metadatos de geonode:tasa_mortalidad_infantil2010_9812b390 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_infantil2010_9812b390/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Mortalidad Infantil 2005-2010, Bolivia"
    alt_label:
      - "geonode:tasa_mortalidad_infantil2010_9812b390"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_infantil2010_9812b390"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_infantil2010_9812b390/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450435
      sha256: "6633e00c7ee5278ed80f00cc957dee795080e8720752b35d85e30118036aa475"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_infantil2010_9812b390/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248651
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_infantil2010_9812b390/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 179787
      sha256: "47525ad65aabf9383c6ff4a3790e3173aa17ec40c21bee027a508eeb75fc0114"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_infantil2010_9812b390/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_infantil2010_9812b390/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_infantil2010_9812b390/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tasa de Mortalidad Infantil 2005-2010, Bolivia

Información del número de niños que fallecen antes de cumplir el primer año de vida, por cada 1.000 nacidos vivos durante un año determinado. Los departamentos con mayor tasa son: Oruro y Potosí. Elaborado con datos del Instituto Nacional de Estadística. Se usaron proyecciones de la Población por Departamentos, según sexo y grupos de edad, 2000-2030, provistos por el INE-UNFPA-CEPAL.

## Ficha técnica

- **Capa original:** `geonode:tasa_mortalidad_infantil2010_9812b390`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_infantil2010_9812b390`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_infantil2010_9812b390)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_infantil2010_9812b390/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_infantil2010_9812b390) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa_mortalidad_infantil2010_9812b390`).
[^metadata]: Metadatos de geonode:tasa_mortalidad_infantil2010_9812b390 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_infantil2010_9812b390/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa_mortalidad_infantil2010_9812b390/datapackage.json`).
