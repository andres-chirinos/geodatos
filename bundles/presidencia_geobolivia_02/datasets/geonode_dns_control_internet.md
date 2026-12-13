---
type: "Dataset"
title: "Localización puntos de conectividad y accesibilidad a internet, Bolivia 2017"
description: "RIPE NCC está construyendo la red de medición de Internet más grande jamás creada. RIPE Atlas emplea una red global de sondeos que miden la conectividad y accesibilidad a Internet, proporcionando una comprensión sin precedentes del estado de Internet en tiempo real. El Sistema de Nombres de Dominio…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dns_control_internet"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dns_control_internet)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_control_internet/metadata.json"
    title: "Metadatos de geonode:dns_control_internet en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_control_internet/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización puntos de conectividad y accesibilidad a internet, Bolivia 2017"
    alt_label:
      - "geonode:dns_control_internet"
      - "geodatosbolivia_presidencia_geobolivia_geonode_dns_control_internet"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dns_control_internet/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2887
      sha256: "4f541f8e4335763579f1dd4911086b82ebb6055f7caac725fe1041da8df980c8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dns_control_internet/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3642
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dns_control_internet/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18361
      sha256: "be6c16fa16a9cb1054a37893a30b0f9272e30d5dfd84e661023595550c5a303c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_control_internet/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_control_internet/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_control_internet/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.505968, -19.04245, -65.239625, -15.100085]
---

# Localización puntos de conectividad y accesibilidad a internet, Bolivia 2017

RIPE NCC está construyendo la red de medición de Internet más grande jamás creada. RIPE Atlas emplea una red global de sondeos que miden la conectividad y accesibilidad a Internet, proporcionando una comprensión sin precedentes del estado de Internet en tiempo real. El Sistema de Nombres de Dominio (DNS, según sus siglas en inglés) es como una guía telefónica para Internet y facilita las solicitudes que se hacen a páginas web en específico. Básicamente los DNS se aseguran de que llegues al sitio correcto cada vez que escribes la dirección de una web en tu navegador

## Ficha técnica

- **Capa original:** `geonode:dns_control_internet`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_dns_control_internet`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dns_control_internet)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-68.505968, -19.04245, -65.239625, -15.100085]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_control_internet/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dns_control_internet) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dns_control_internet`).
[^metadata]: Metadatos de geonode:dns_control_internet en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_control_internet/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_control_internet/datapackage.json`).
