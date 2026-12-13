---
type: "Dataset"
title: "Zonas de Valor"
description: "Zonas tributarias vigente"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_zonasvalor2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_zonasvalor2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonasvalor2015/metadata.json"
    title: "Metadatos de catastro:zonasvalor2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonasvalor2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas de Valor"
    alt_label:
      - "catastro:zonasvalor2015"
      - "geodatosbolivia_lapaz_sit_alt_catastro_zonasvalor2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_zonasvalor2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 179620
      sha256: "f49c4b75e537280e776471265cddf34700bd08cc88586b6d33c26ea358f29a55"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_zonasvalor2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 768014
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_zonasvalor2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61934
      sha256: "50fa9b0471767eaa04e7dec77ae9652d6c2f755e9afb1fd2e62f657f38a918ce"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonasvalor2015/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonasvalor2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonasvalor2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623989, -15.496734]
---

# Zonas de Valor

Zonas tributarias vigente

## Ficha técnica

- **Capa original:** `catastro:zonasvalor2015`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_zonasvalor2015`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_zonasvalor2015)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 108
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623989, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonasvalor2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_zonasvalor2015) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_zonasvalor2015`).
[^metadata]: Metadatos de catastro:zonasvalor2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonasvalor2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_zonasvalor2015/datapackage.json`).
