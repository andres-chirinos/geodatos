---
type: "Dataset"
title: "Localización de Sucursales y Supermercados EMAPA_ 2017"
description: "El mapa muestra las sucursales y supermercados de la Empresa de Apoyo a la Producción de Alimentos (EMAPA), estos espacios son para la comercialización de los productos nacionales y promocionar la industria nacional evitando la especulación de precios. Elaborado por EMAPA y actualizado a marzo del…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sucursales_emapa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sucursales_emapa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sucursales_emapa/metadata.json"
    title: "Metadatos de geonode:sucursales_emapa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sucursales_emapa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Sucursales y Supermercados EMAPA_ 2017"
    alt_label:
      - "geonode:sucursales_emapa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sucursales_emapa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sucursales_emapa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6587
      sha256: "e4e80637b227ac070929f825c1e39ed020e3f627953f19614842e43d087678b3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sucursales_emapa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12877
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sucursales_emapa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19856
      sha256: "1df60b9179dc043d3bba9ae6b786ab11080c97da9acf5c957bb4d44cb8177cba"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sucursales_emapa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sucursales_emapa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sucursales_emapa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.20977, -22.003679, -63.205881, -10.815912]
---

# Localización de Sucursales y Supermercados EMAPA_ 2017

El mapa muestra las sucursales y supermercados de la Empresa de Apoyo a la Producción de Alimentos (EMAPA), estos espacios son para la comercialización de los productos nacionales y promocionar la industria nacional evitando la especulación de precios. Elaborado por EMAPA y actualizado a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:sucursales_emapa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sucursales_emapa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sucursales_emapa)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-68.20977, -22.003679, -63.205881, -10.815912]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sucursales_emapa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sucursales_emapa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sucursales_emapa`).
[^metadata]: Metadatos de geonode:sucursales_emapa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sucursales_emapa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sucursales_emapa/datapackage.json`).
