---
type: "Dataset"
title: "Localización puntos de conectividad y accesibilidad a internet, Bolivia a diciembre (2017)"
description: "RIPE NCC está construyendo la red de medición de Internet más grande jamás creada. RIPE Atlas emplea una red global de sondeos que miden la conectividad y accesibilidad a Internet, proporcionando una comprensión sin precedentes del estado de Internet en tiempo real. El Sistema de Nombres de Dominio…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_dns_ci_30_96a29f72"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_dns_ci_30_96a29f72)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_ci_30_96a29f72/metadata.json"
    title: "Metadatos de geonode:dns_ci_30_96a29f72 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_ci_30_96a29f72/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización puntos de conectividad y accesibilidad a internet, Bolivia a diciembre (2017)"
    alt_label:
      - "geonode:dns_ci_30_96a29f72"
      - "geodatosbolivia_planificacion_geobolivia_geonode_dns_ci_30_96a29f72"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_dns_ci_30_96a29f72/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3848
      sha256: "8aec324c5dbd2534bba9aef350b2c4d8e027432167b2a4812a37c7eb4c0034cb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_dns_ci_30_96a29f72/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7651
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_dns_ci_30_96a29f72/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19165
      sha256: "21f1ef6bcf3ebcd9cacf86790180fda3fdb46ae9acf30d137752ea7b031b1bf9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_ci_30_96a29f72/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_ci_30_96a29f72/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_ci_30_96a29f72/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.505968, -21.562371, -63.198427, -12.285018]
---

# Localización puntos de conectividad y accesibilidad a internet, Bolivia a diciembre (2017)

RIPE NCC está construyendo la red de medición de Internet más grande jamás creada. RIPE Atlas emplea una red global de sondeos que miden la conectividad y accesibilidad a Internet, proporcionando una comprensión sin precedentes del estado de Internet en tiempo real. El Sistema de Nombres de Dominio (DNS, según sus siglas en inglés) es como una guía telefónica para Internet y facilita las solicitudes que se hacen a páginas web en específico. Básicamente los DNS se aseguran de que llegues al sitio correcto cada vez que escribes la dirección de una web en tu navegador Dato actualizado al 22 de diciembre del 2017.

## Ficha técnica

- **Capa original:** `geonode:dns_ci_30_96a29f72`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_dns_ci_30_96a29f72`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_dns_ci_30_96a29f72)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-68.505968, -21.562371, -63.198427, -12.285018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_ci_30_96a29f72/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_dns_ci_30_96a29f72) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_dns_ci_30_96a29f72`).
[^metadata]: Metadatos de geonode:dns_ci_30_96a29f72 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_ci_30_96a29f72/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_ci_30_96a29f72/datapackage.json`).
