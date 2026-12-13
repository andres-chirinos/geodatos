---
type: "Dataset"
title: "Tasa de Alfabetismo de la Población de 15 años o más por Municipio_ Bolivia 2012"
description: "El mapa muestra la tasa de alfabetismo de la población de 15 años o más por municipio, en base a los datos del Censo 2012, la tasa de alfabetización es el porcentaje de la población que sabe leer o escribir después de determinada edad, en Bolivia alcanzaba a un 94,9%, por tanto, registraba una tasa…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa_alfabetismo_bolivia2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasa_alfabetismo_bolivia2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_alfabetismo_bolivia2012/metadata.json"
    title: "Metadatos de geonode:tasa_alfabetismo_bolivia2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_alfabetismo_bolivia2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Alfabetismo de la Población de 15 años o más por Municipio_ Bolivia 2012"
    alt_label:
      - "geonode:tasa_alfabetismo_bolivia2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tasa_alfabetismo_bolivia2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa_alfabetismo_bolivia2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7435419
      sha256: "a0a2a95285fff631ad41eee9c4a17019943bc9b44661a8602809483cd829a869"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa_alfabetismo_bolivia2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19819747
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa_alfabetismo_bolivia2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1175511
      sha256: "796d363e9f0bffad37f217e74dc6fc43383ec599cb97dd34b3f5da8883351908"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_alfabetismo_bolivia2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_alfabetismo_bolivia2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_alfabetismo_bolivia2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tasa de Alfabetismo de la Población de 15 años o más por Municipio_ Bolivia 2012

El mapa muestra la tasa de alfabetismo de la población de 15 años o más por municipio, en base a los datos del Censo 2012, la tasa de alfabetización es el porcentaje de la población que sabe leer o escribir después de determinada edad, en Bolivia alcanzaba a un 94,9%, por tanto, registraba una tasa de analfabetismo del 5,1%, el alfabetismo en hombres fue 97,6% y Mujeres 92,3%, los límites municipales solo tienen carácter referencial. Información obtenida del Instituto Nacional de Estadística (INE), a junio del 2019.

## Ficha técnica

- **Capa original:** `geonode:tasa_alfabetismo_bolivia2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tasa_alfabetismo_bolivia2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa_alfabetismo_bolivia2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_alfabetismo_bolivia2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasa_alfabetismo_bolivia2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa_alfabetismo_bolivia2012`).
[^metadata]: Metadatos de geonode:tasa_alfabetismo_bolivia2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_alfabetismo_bolivia2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_alfabetismo_bolivia2012/datapackage.json`).
