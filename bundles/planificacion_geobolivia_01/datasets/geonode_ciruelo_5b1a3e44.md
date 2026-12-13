---
type: "Dataset"
title: "Producción de Ciruelo en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de los Valles Cerrados y parte del Altiplano. La zona de producción con potencial se ubica al sur-este de la zona de los Valles Cerrados. Los municipios de Sapahaqui, Palca y Luribay, representan los municipios con mayor producción d…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ciruelo_5b1a3e44"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ciruelo_5b1a3e44)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ciruelo_5b1a3e44/metadata.json"
    title: "Metadatos de geonode:ciruelo_5b1a3e44 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ciruelo_5b1a3e44/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Ciruelo en el Departamento de La Paz"
    alt_label:
      - "geonode:ciruelo_5b1a3e44"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ciruelo_5b1a3e44"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ciruelo_5b1a3e44/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 142097
      sha256: "62a5adbf11a093baedfe4dcfcb3058f706566702a9aeb61768236ac1e23dab84"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ciruelo_5b1a3e44/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 365732
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ciruelo_5b1a3e44/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52555
      sha256: "e74dda0f1d61afad9b6182c2b602fccad0a10829f8155d5dc0909df8a127c1a4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ciruelo_5b1a3e44/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ciruelo_5b1a3e44/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ciruelo_5b1a3e44/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.192143, -17.63193, -66.815678, -15.251429]
---

# Producción de Ciruelo en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de los Valles Cerrados y parte del Altiplano. La zona de producción con potencial se ubica al sur-este de la zona de los Valles Cerrados. Los municipios de Sapahaqui, Palca y Luribay, representan los municipios con mayor producción de ciruelo, representan el 99% de la producción total del departamento.

## Ficha técnica

- **Capa original:** `geonode:ciruelo_5b1a3e44`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ciruelo_5b1a3e44`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ciruelo_5b1a3e44)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-69.192143, -17.63193, -66.815678, -15.251429]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ciruelo_5b1a3e44/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ciruelo_5b1a3e44) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ciruelo_5b1a3e44`).
[^metadata]: Metadatos de geonode:ciruelo_5b1a3e44 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ciruelo_5b1a3e44/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ciruelo_5b1a3e44/datapackage.json`).
