---
type: "Dataset"
title: "Localización de Pozos Petroleros YPFB_ Bolivia"
description: "El mapa muestra la localización de Pozos Petroleros exploratorios y en explotación recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pozos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pozos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos/metadata.json"
    title: "Metadatos de geonode:pozos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Pozos Petroleros YPFB_ Bolivia"
    alt_label:
      - "geonode:pozos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pozos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pozos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 112990
      sha256: "ca30ed7bf60508b2eee3a4d4e029f68d4ae61b77e6586689cd604d1a03db9063"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pozos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 723442
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pozos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46394
      sha256: "3d379a1d0039649ca0690c0a795dcb34494dcb10248fd9c8bd1a4ebb9f45133c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.955172, -22.722694, -58.554572, -11.603312]
---

# Localización de Pozos Petroleros YPFB_ Bolivia

El mapa muestra la localización de Pozos Petroleros exploratorios y en explotación recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB.

## Ficha técnica

- **Capa original:** `geonode:pozos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pozos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pozos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2402
- **Extensión WGS84:** `[-68.955172, -22.722694, -58.554572, -11.603312]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pozos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pozos`).
[^metadata]: Metadatos de geonode:pozos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos/datapackage.json`).
