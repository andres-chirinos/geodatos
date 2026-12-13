---
type: "Dataset"
title: "Localización de Líneas Sísmicas 2D YPFB, Bolivia"
description: "Localización de Líneas Sísmica 2D recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sismica_2d_4c766354"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sismica_2d_4c766354)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismica_2d_4c766354/metadata.json"
    title: "Metadatos de geonode:sismica_2d_4c766354 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismica_2d_4c766354/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Líneas Sísmicas 2D YPFB, Bolivia"
    alt_label:
      - "geonode:sismica_2d_4c766354"
      - "geodatosbolivia_planificacion_geobolivia_geonode_sismica_2d_4c766354"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sismica_2d_4c766354/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 194003
      sha256: "d3ddac2b30235130da669b52defc129cfba31e8eb087e8f33daf1aee474db6a1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sismica_2d_4c766354/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1073880
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sismica_2d_4c766354/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 121229
      sha256: "0d5b1daf52b1a5059888ca264371ce335028dce56583a4538c958c702a8e723e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismica_2d_4c766354/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismica_2d_4c766354/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismica_2d_4c766354/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.559879, -22.40036, -58.420435, -10.943121]
---

# Localización de Líneas Sísmicas 2D YPFB, Bolivia

Localización de Líneas Sísmica 2D recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB.

## Ficha técnica

- **Capa original:** `geonode:sismica_2d_4c766354`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_sismica_2d_4c766354`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sismica_2d_4c766354)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2943
- **Extensión WGS84:** `[-69.559879, -22.40036, -58.420435, -10.943121]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismica_2d_4c766354/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sismica_2d_4c766354) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sismica_2d_4c766354`).
[^metadata]: Metadatos de geonode:sismica_2d_4c766354 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismica_2d_4c766354/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismica_2d_4c766354/datapackage.json`).
