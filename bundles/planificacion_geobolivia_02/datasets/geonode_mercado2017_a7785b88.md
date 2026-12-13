---
type: "Dataset"
title: "Localización de mercados Bolivia (2017)"
description: "Información geoespacial de la localización de los mercados populares que se hallan en el territorio nacional, donde se desarrollan diferentes actvidades económicas, datos actualizados por el Ministerio de Desarrollo Productivo y Economia Plural a marzo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mercado2017_a7785b88"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mercado2017_a7785b88)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercado2017_a7785b88/metadata.json"
    title: "Metadatos de geonode:mercado2017_a7785b88 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercado2017_a7785b88/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de mercados Bolivia (2017)"
    alt_label:
      - "geonode:mercado2017_a7785b88"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mercado2017_a7785b88"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mercado2017_a7785b88/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37521
      sha256: "a869f7786e5e631fa3d614dcf101ca1dc395288c0c4f79976e18869126ca1d81"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mercado2017_a7785b88/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 199583
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mercado2017_a7785b88/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31817
      sha256: "ae5175ef33a20cbebcf5c20c333ba8597f209e04459f8e8031e32ba629f5e2d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercado2017_a7785b88/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercado2017_a7785b88/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercado2017_a7785b88/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.085864, -22.743541, -57.712068, -10.817612]
---

# Localización de mercados Bolivia (2017)

Información geoespacial de la localización de los mercados populares que se hallan en el territorio nacional, donde se desarrollan diferentes actvidades económicas, datos actualizados por el Ministerio de Desarrollo Productivo y Economia Plural a marzo 2017.

## Ficha técnica

- **Capa original:** `geonode:mercado2017_a7785b88`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mercado2017_a7785b88`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mercado2017_a7785b88)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 628
- **Extensión WGS84:** `[-69.085864, -22.743541, -57.712068, -10.817612]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercado2017_a7785b88/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mercado2017_a7785b88) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mercado2017_a7785b88`).
[^metadata]: Metadatos de geonode:mercado2017_a7785b88 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercado2017_a7785b88/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercado2017_a7785b88/datapackage.json`).
