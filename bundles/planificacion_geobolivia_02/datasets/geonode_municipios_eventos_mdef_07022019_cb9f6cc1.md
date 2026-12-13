---
type: "Dataset"
title: "Municipios eventos MDEF 07/02/2019"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_07022019_cb9f6cc1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_07022019_cb9f6cc1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_07022019_cb9f6cc1/metadata.json"
    title: "Metadatos de geonode:municipios_eventos_mdef_07022019_cb9f6cc1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_07022019_cb9f6cc1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios eventos MDEF 07/02/2019"
    alt_label:
      - "geonode:municipios_eventos_mdef_07022019_cb9f6cc1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_07022019_cb9f6cc1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_07022019_cb9f6cc1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1153864
      sha256: "d2376520a320504617922221054e08a22912fe7fc7f8b03d8f689b74dbb8a9ca"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_07022019_cb9f6cc1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2496243
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_07022019_cb9f6cc1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106289
      sha256: "31cb5dfd317a2a52872dc39ef3573f4c1894f23e167c63a8f3e0502690222f31"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_07022019_cb9f6cc1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_07022019_cb9f6cc1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_07022019_cb9f6cc1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.519522, -22.56565, -62.807479, -12.003533]
---

# Municipios eventos MDEF 07/02/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_eventos_mdef_07022019_cb9f6cc1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_07022019_cb9f6cc1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_07022019_cb9f6cc1)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-68.519522, -22.56565, -62.807479, -12.003533]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_07022019_cb9f6cc1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_07022019_cb9f6cc1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_07022019_cb9f6cc1`).
[^metadata]: Metadatos de geonode:municipios_eventos_mdef_07022019_cb9f6cc1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_07022019_cb9f6cc1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_07022019_cb9f6cc1/datapackage.json`).
