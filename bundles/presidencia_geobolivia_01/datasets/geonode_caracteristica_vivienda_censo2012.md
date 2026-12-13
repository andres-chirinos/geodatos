---
type: "Dataset"
title: "Tenencia de la Vivienda según Municipio Censo 2012_ Bolivia"
description: "El mapa muestra las características de la tenencia de vivienda según Municipio como ser; total de vivienda, particular, colectiva, propia, alquilada, en contrato anticrético y alquiler, cedida por servicios, prestada por parientes o amigos y otra, elaborado en base a los datos del Censo 2012 por Ge…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caracteristica_vivienda_censo2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_caracteristica_vivienda_censo2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caracteristica_vivienda_censo2012/metadata.json"
    title: "Metadatos de geonode:caracteristica_vivienda_censo2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caracteristica_vivienda_censo2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tenencia de la Vivienda según Municipio Censo 2012_ Bolivia"
    alt_label:
      - "geonode:caracteristica_vivienda_censo2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_caracteristica_vivienda_censo2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caracteristica_vivienda_censo2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7439101
      sha256: "ea70f36ac629085697edc9da788020774a9879de3689097311219521b1340630"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caracteristica_vivienda_censo2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19846135
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caracteristica_vivienda_censo2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1210065
      sha256: "75d0d6831a6310bcf39de3d1ac882f6a8102cd3f29e6a5b5f60cf2d1bbb2c274"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caracteristica_vivienda_censo2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caracteristica_vivienda_censo2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caracteristica_vivienda_censo2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tenencia de la Vivienda según Municipio Censo 2012_ Bolivia

El mapa muestra las características de la tenencia de vivienda según Municipio como ser; total de vivienda, particular, colectiva, propia, alquilada, en contrato anticrético y alquiler, cedida por servicios, prestada por parientes o amigos y otra, elaborado en base a los datos del Censo 2012 por GeoBolivia y con datos obtenidos del Instituto Nacional de Estadística. Cabe mencionar que los límites municipales solo son de carácter "referencial" y no tiene ningún valor jurídico legal.

## Ficha técnica

- **Capa original:** `geonode:caracteristica_vivienda_censo2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_caracteristica_vivienda_censo2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caracteristica_vivienda_censo2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caracteristica_vivienda_censo2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_caracteristica_vivienda_censo2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caracteristica_vivienda_censo2012`).
[^metadata]: Metadatos de geonode:caracteristica_vivienda_censo2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caracteristica_vivienda_censo2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caracteristica_vivienda_censo2012/datapackage.json`).
