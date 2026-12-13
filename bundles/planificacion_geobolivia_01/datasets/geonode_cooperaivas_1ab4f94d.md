---
type: "Dataset"
title: "Ubicación de cooperativas de ahorro y crédito en Bolivia (2012)"
description: "Información geoespacial de la distribución espacial de los puntos de atención de las entidades financieras conocidas como Cooperativas que brindan servicios de crédito y fomento a pequeñas empresas en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actuali…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cooperaivas_1ab4f94d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cooperaivas_1ab4f94d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cooperaivas_1ab4f94d/metadata.json"
    title: "Metadatos de geonode:cooperaivas_1ab4f94d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cooperaivas_1ab4f94d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de cooperativas de ahorro y crédito en Bolivia (2012)"
    alt_label:
      - "geonode:cooperaivas_1ab4f94d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cooperaivas_1ab4f94d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cooperaivas_1ab4f94d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13519
      sha256: "7d96fbc1585dd2c8b6e1c38288549a8557d89b18cfb90378dc84519add7e38ea"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cooperaivas_1ab4f94d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84335
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cooperaivas_1ab4f94d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23706
      sha256: "6cda147c60f16a4b2ca5cbccf588243c1949a7fc57941d15fa13582f085593e9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cooperaivas_1ab4f94d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cooperaivas_1ab4f94d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cooperaivas_1ab4f94d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.753994, -22.735189, -57.710758, -10.810206]
---

# Ubicación de cooperativas de ahorro y crédito en Bolivia (2012)

Información geoespacial de la distribución espacial de los puntos de atención de las entidades financieras conocidas como Cooperativas que brindan servicios de crédito y fomento a pequeñas empresas en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al año 2012.

## Ficha técnica

- **Capa original:** `geonode:cooperaivas_1ab4f94d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cooperaivas_1ab4f94d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cooperaivas_1ab4f94d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 213
- **Extensión WGS84:** `[-68.753994, -22.735189, -57.710758, -10.810206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cooperaivas_1ab4f94d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cooperaivas_1ab4f94d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cooperaivas_1ab4f94d`).
[^metadata]: Metadatos de geonode:cooperaivas_1ab4f94d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cooperaivas_1ab4f94d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cooperaivas_1ab4f94d/datapackage.json`).
