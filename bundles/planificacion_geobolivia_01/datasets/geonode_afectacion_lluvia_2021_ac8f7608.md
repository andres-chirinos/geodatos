---
type: "Dataset"
title: "Cantidad de Familias afectadas por lluvia el año (2021)"
description: "Representa la cantidad de viviendas afectadas por lluvias el año 2021, esta información fue generada por el Viceministerio de Defensa Civil."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2021_ac8f7608"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2021_ac8f7608)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2021_ac8f7608/metadata.json"
    title: "Metadatos de geonode:afectacion_lluvia_2021_ac8f7608 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2021_ac8f7608/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cantidad de Familias afectadas por lluvia el año (2021)"
    alt_label:
      - "geonode:afectacion_lluvia_2021_ac8f7608"
      - "geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2021_ac8f7608"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2021_ac8f7608/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8256552
      sha256: "5cf9273b5b64c4680c3ab2b9d32982b3ef312d2795855f378de3b816b05f9efb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2021_ac8f7608/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27800872
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2021_ac8f7608/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1992064
      sha256: "014f9a731c5de92031a77bd32c9d88b66a812d443d46b1accfb58f04a5ec1b5c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2021_ac8f7608/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2021_ac8f7608/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2021_ac8f7608/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Cantidad de Familias afectadas por lluvia el año (2021)

Representa la cantidad de viviendas afectadas por lluvias el año 2021, esta información fue generada por el Viceministerio de Defensa Civil.

## Ficha técnica

- **Capa original:** `geonode:afectacion_lluvia_2021_ac8f7608`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2021_ac8f7608`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2021_ac8f7608)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2021_ac8f7608/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2021_ac8f7608) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2021_ac8f7608`).
[^metadata]: Metadatos de geonode:afectacion_lluvia_2021_ac8f7608 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2021_ac8f7608/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2021_ac8f7608/datapackage.json`).
