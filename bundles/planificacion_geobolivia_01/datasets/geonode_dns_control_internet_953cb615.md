---
type: "Dataset"
title: "Localización puntos de conectividad y accesibilidad a internet, Bolivia (2017)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_dns_control_internet_953cb615"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_dns_control_internet_953cb615)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_control_internet_953cb615/metadata.json"
    title: "Metadatos de geonode:dns_control_internet_953cb615 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_control_internet_953cb615/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización puntos de conectividad y accesibilidad a internet, Bolivia (2017)"
    alt_label:
      - "geonode:dns_control_internet_953cb615"
      - "geodatosbolivia_planificacion_geobolivia_geonode_dns_control_internet_953cb615"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_dns_control_internet_953cb615/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2910
      sha256: "7ce88cff8807d80d94cba67133720146b82ee810754c5b530be3a79c12cba612"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_dns_control_internet_953cb615/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3815
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_dns_control_internet_953cb615/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18343
      sha256: "d069dc183335ac1fb90421dd437b6cfac81497e971522c992753756c0bfd14e9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_control_internet_953cb615/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_control_internet_953cb615/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_control_internet_953cb615/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.505968, -19.04245, -65.239625, -15.100085]
---

# Localización puntos de conectividad y accesibilidad a internet, Bolivia (2017)

RIPE NCC está construyendo la red de medición de Internet más grande jamás creada. RIPE Atlas emplea una red global de sondeos que miden la conectividad y accesibilidad a Internet, proporcionando una comprensión sin precedentes del estado de Internet en tiempo real. El Sistema de Nombres de Dominio (DNS, según sus siglas en inglés) es como una guía telefónica para Internet y facilita las solicitudes que se hacen a páginas web en específico. Básicamente los DNS se aseguran de que llegues al sitio correcto cada vez que escribes la dirección de una web en tu navegador

## Ficha técnica

- **Capa original:** `geonode:dns_control_internet_953cb615`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_dns_control_internet_953cb615`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_dns_control_internet_953cb615)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-68.505968, -19.04245, -65.239625, -15.100085]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_control_internet_953cb615/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_dns_control_internet_953cb615) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_dns_control_internet_953cb615`).
[^metadata]: Metadatos de geonode:dns_control_internet_953cb615 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_control_internet_953cb615/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_dns_control_internet_953cb615/datapackage.json`).
