---
type: "Dataset"
title: "Distritos Municipio Nuestra Señora de La Paz (2020)"
description: "Información geoespacial 23 distritos que conforman el municipio de Nuestra Señora de La Paz tanto urbano y rural, los límites corresponde a la gestión 2019. Información obtenida del Gobierno Autónomo Municipal de La Paz al 20 octubre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_gamlp_2019_486c0e79"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distrito_gamlp_2019_486c0e79)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_gamlp_2019_486c0e79/metadata.json"
    title: "Metadatos de geonode:distrito_gamlp_2019_486c0e79 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_gamlp_2019_486c0e79/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Municipio Nuestra Señora de La Paz (2020)"
    alt_label:
      - "geonode:distrito_gamlp_2019_486c0e79"
      - "geodatosbolivia_planificacion_geobolivia_geonode_distrito_gamlp_2019_486c0e79"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_gamlp_2019_486c0e79/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 155342
      sha256: "ddaa5a2314d3664697d809d25c57b9c270277fd06ab3388dd0bbb518aac96c9f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_gamlp_2019_486c0e79/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 465883
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_gamlp_2019_486c0e79/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49454
      sha256: "cb4bb6aeb6bd19da5ceb73edfda9a5c6ca2e0dadc5777a0e9c88bf28aa8a8749"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_gamlp_2019_486c0e79/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_gamlp_2019_486c0e79/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_gamlp_2019_486c0e79/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# Distritos Municipio Nuestra Señora de La Paz (2020)

Información geoespacial 23 distritos que conforman el municipio de Nuestra Señora de La Paz tanto urbano y rural, los límites corresponde a la gestión 2019. Información obtenida del Gobierno Autónomo Municipal de La Paz al 20 octubre del 2020.

## Ficha técnica

- **Capa original:** `geonode:distrito_gamlp_2019_486c0e79`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_distrito_gamlp_2019_486c0e79`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_gamlp_2019_486c0e79)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_gamlp_2019_486c0e79/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distrito_gamlp_2019_486c0e79) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_gamlp_2019_486c0e79`).
[^metadata]: Metadatos de geonode:distrito_gamlp_2019_486c0e79 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_gamlp_2019_486c0e79/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_gamlp_2019_486c0e79/datapackage.json`).
