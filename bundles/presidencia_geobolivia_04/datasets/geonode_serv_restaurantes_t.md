---
type: "Dataset"
title: "Servicio de Resturantes Bolivia 2024"
description: "Distribución de Restaurantes, comida rapida, cafe, plaza de comidas, heladerias, bares."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_serv_restaurantes_t"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_serv_restaurantes_t)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_serv_restaurantes_t/metadata.json"
    title: "Metadatos de geonode:serv_restaurantes_t en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_serv_restaurantes_t/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Servicio de Resturantes Bolivia 2024"
    alt_label:
      - "geonode:serv_restaurantes_t"
      - "geodatosbolivia_presidencia_geobolivia_geonode_serv_restaurantes_t"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_serv_restaurantes_t/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 198243
      sha256: "71a77437ff2cae3032effa393c646b0259db5a4113e6ace79a6e66b5b2281740"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_serv_restaurantes_t/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2233383
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_serv_restaurantes_t/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80671
      sha256: "356710438c4f581f28b3aeccbac3b3736f9e8a9f8297c9b90b9bb5982b0f9e36"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_serv_restaurantes_t/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_serv_restaurantes_t/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_serv_restaurantes_t/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.445, -22.264, -57.71, -9.667]
---

# Servicio de Resturantes Bolivia 2024

Distribución de Restaurantes, comida rapida, cafe, plaza de comidas, heladerias, bares.

## Ficha técnica

- **Capa original:** `geonode:serv_restaurantes_t`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_serv_restaurantes_t`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_serv_restaurantes_t)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5775
- **Extensión WGS84:** `[-69.445, -22.264, -57.71, -9.667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_serv_restaurantes_t/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_serv_restaurantes_t) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_serv_restaurantes_t`).
[^metadata]: Metadatos de geonode:serv_restaurantes_t en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_serv_restaurantes_t/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_serv_restaurantes_t/datapackage.json`).
