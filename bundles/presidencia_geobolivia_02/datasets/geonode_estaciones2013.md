---
type: "Dataset"
title: "Estaciones de gas natural e hidrocarburos líquidos_ YPFB Transporte - 2013"
description: "La presente información muestra la distribución espacial de los distintos tipos de estaciones administrados por Yacimientos Petrolíferos Fiscales Bolivianos. Entre las cuales se presentan: estaciones de regulación y bombeo de hidrocarburos líquidos (petróleo crudo, excedentes de refinación y conden…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estaciones2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones2013/metadata.json"
    title: "Metadatos de geonode:estaciones2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de gas natural e hidrocarburos líquidos_ YPFB Transporte - 2013"
    alt_label:
      - "geonode:estaciones2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estaciones2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6174
      sha256: "b553d9fa306e19c646ccd231c4f601605c198753f845dd1832e2b70a482c99e9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16304
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24160
      sha256: "cdb89fc99ee2a8836a61dec23fe90180ae74b02cc29a88a9323313e1222ca385"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.284719, -22.041474, -62.90475, -16.579206]
---

# Estaciones de gas natural e hidrocarburos líquidos_ YPFB Transporte - 2013

La presente información muestra la distribución espacial de los distintos tipos de estaciones administrados por Yacimientos Petrolíferos Fiscales Bolivianos. Entre las cuales se presentan: estaciones de regulación y bombeo de hidrocarburos líquidos (petróleo crudo, excedentes de refinación y condensado), estaciones de compresión de GLP (Gas Licuado de Petroleo), oficinas y otras . Elaborado con datos actualizados a marzo de 2013 por YPFB Transporte S.A., empresa nacional que trabaja con tecnología de punta, normas y certificaciones internacionales.

## Ficha técnica

- **Capa original:** `geonode:estaciones2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estaciones2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones2013)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 64
- **Extensión WGS84:** `[-70.284719, -22.041474, -62.90475, -16.579206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estaciones2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones2013`).
[^metadata]: Metadatos de geonode:estaciones2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones2013/datapackage.json`).
