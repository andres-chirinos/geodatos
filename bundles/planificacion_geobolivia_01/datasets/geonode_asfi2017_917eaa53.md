---
type: "Dataset"
title: "Localización de Entidades Bancarias en Bolivia (2017)"
description: "Información geoespacial de la distribución de: Agencias, Oficinas, Cajeros Automáticos Externo Internos, Cajeros Automáticos para Personas con Discapacidad, Puntos de Atención, Sucursales y Ventanillas, de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro crédi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi2017_917eaa53"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi2017_917eaa53)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2017_917eaa53/metadata.json"
    title: "Metadatos de geonode:asfi2017_917eaa53 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2017_917eaa53/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Entidades Bancarias en Bolivia (2017)"
    alt_label:
      - "geonode:asfi2017_917eaa53"
      - "geodatosbolivia_planificacion_geobolivia_geonode_asfi2017_917eaa53"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi2017_917eaa53/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 539572
      sha256: "5c7a99b1c06f155acde2a606c9e751063d0c283f20479d3b7e84361910727d51"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi2017_917eaa53/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3704636
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi2017_917eaa53/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114839
      sha256: "c9939298a084b9d0056524cebacc6e5269d2761f2d0d0ed35c6020ef3f18a49c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2017_917eaa53/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2017_917eaa53/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2017_917eaa53/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.448425, -22.738742, -57.708106, -10.810206]
---

# Localización de Entidades Bancarias en Bolivia (2017)

Información geoespacial de la distribución de: Agencias, Oficinas, Cajeros Automáticos Externo Internos, Cajeros Automáticos para Personas con Discapacidad, Puntos de Atención, Sucursales y Ventanillas, de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro créditos en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a abril 2017.

## Ficha técnica

- **Capa original:** `geonode:asfi2017_917eaa53`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_asfi2017_917eaa53`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi2017_917eaa53)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7269
- **Extensión WGS84:** `[-69.448425, -22.738742, -57.708106, -10.810206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2017_917eaa53/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi2017_917eaa53) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi2017_917eaa53`).
[^metadata]: Metadatos de geonode:asfi2017_917eaa53 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2017_917eaa53/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2017_917eaa53/datapackage.json`).
