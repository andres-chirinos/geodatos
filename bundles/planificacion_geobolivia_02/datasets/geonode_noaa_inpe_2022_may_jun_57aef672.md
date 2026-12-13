---
type: "Dataset"
title: "Monitoreo de Focos de Calor en Bolivia Satélite NOAA de Mayo a Junio, INPE (2022)"
description: "Información geoespacial de la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite NOAA y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de mayo al 30 de junio del 2022, los datos registrados durante este tiempo…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_noaa_inpe_2022_may_jun_57aef672"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_noaa_inpe_2022_may_jun_57aef672)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_noaa_inpe_2022_may_jun_57aef672/metadata.json"
    title: "Metadatos de geonode:noaa_inpe_2022_may_jun_57aef672 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_noaa_inpe_2022_may_jun_57aef672/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de Focos de Calor en Bolivia Satélite NOAA de Mayo a Junio, INPE (2022)"
    alt_label:
      - "geonode:noaa_inpe_2022_may_jun_57aef672"
      - "geodatosbolivia_planificacion_geobolivia_geonode_noaa_inpe_2022_may_jun_57aef672"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_noaa_inpe_2022_may_jun_57aef672/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1595399
      sha256: "7f99029bc2cd1ffad514c4e815ab4c98fe73ff7a023759a512953b864028c82c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_noaa_inpe_2022_may_jun_57aef672/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14787881
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_noaa_inpe_2022_may_jun_57aef672/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 811430
      sha256: "13d70d1f87e9cfc3921dcf7ec2e045f323c9f5c4e77e1f0ed17f0e0ba892fcb3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_noaa_inpe_2022_may_jun_57aef672/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_noaa_inpe_2022_may_jun_57aef672/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_noaa_inpe_2022_may_jun_57aef672/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.34969, -22.79891, -57.72985, -9.83642]
---

# Monitoreo de Focos de Calor en Bolivia Satélite NOAA de Mayo a Junio, INPE (2022)

Información geoespacial de la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite NOAA y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de mayo al 30 de junio del 2022, los datos registrados durante este tiempo llegan a 35.611 focos de calor. Información obtenida de la página web del Instituto Nacional de Investigaciones Espaciales del Brasil (INPE), en fecha 30 junio 2022.

## Ficha técnica

- **Capa original:** `geonode:noaa_inpe_2022_may_jun_57aef672`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_noaa_inpe_2022_may_jun_57aef672`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_noaa_inpe_2022_may_jun_57aef672)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35611
- **Extensión WGS84:** `[-69.34969, -22.79891, -57.72985, -9.83642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_noaa_inpe_2022_may_jun_57aef672/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_noaa_inpe_2022_may_jun_57aef672) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_noaa_inpe_2022_may_jun_57aef672`).
[^metadata]: Metadatos de geonode:noaa_inpe_2022_may_jun_57aef672 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_noaa_inpe_2022_may_jun_57aef672/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_noaa_inpe_2022_may_jun_57aef672/datapackage.json`).
