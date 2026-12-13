---
type: "Dataset"
title: "Localización puntos de conectividad y accesibilidad a internet, Bolivia a diciembre 2017"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dns_ci_30"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dns_ci_30)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_ci_30/metadata.json"
    title: "Metadatos de geonode:dns_ci_30 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_ci_30/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización puntos de conectividad y accesibilidad a internet, Bolivia a diciembre 2017"
    alt_label:
      - "geonode:dns_ci_30"
      - "geodatosbolivia_presidencia_geobolivia_geonode_dns_ci_30"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dns_ci_30/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3797
      sha256: "5664b7119c36501ec20291a33c362c190fc6176c623919584d5a30aced87da0e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dns_ci_30/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7270
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dns_ci_30/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19185
      sha256: "aa8e959674045a84cbcec1717c167e01d650ae6546c6410cbd9a407aa06a41c1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_ci_30/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_ci_30/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_ci_30/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.505968, -21.562371, -63.198427, -12.285018]
---

# Localización puntos de conectividad y accesibilidad a internet, Bolivia a diciembre 2017

RIPE NCC está construyendo la red de medición de Internet más grande jamás creada. RIPE Atlas emplea una red global de sondeos que miden la conectividad y accesibilidad a Internet, proporcionando una comprensión sin precedentes del estado de Internet en tiempo real. El Sistema de Nombres de Dominio (DNS, según sus siglas en inglés) es como una guía telefónica para Internet y facilita las solicitudes que se hacen a páginas web en específico. Básicamente los DNS se aseguran de que llegues al sitio correcto cada vez que escribes la dirección de una web en tu navegador Dato actualizado al 22 de diciembre del 2017.

## Ficha técnica

- **Capa original:** `geonode:dns_ci_30`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_dns_ci_30`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dns_ci_30)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-68.505968, -21.562371, -63.198427, -12.285018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_ci_30/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dns_ci_30) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dns_ci_30`).
[^metadata]: Metadatos de geonode:dns_ci_30 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_ci_30/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dns_ci_30/datapackage.json`).
