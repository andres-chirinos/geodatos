---
type: "Dataset"
title: "Estaciones meteorologicas de 4to orden Bolivia_ 2014"
description: "Esta información presenta la ubicación de estaciones meteorológicas de cuarto orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorología e Hidrología (SENAMHI) con datos actualizados a mayo de 2014."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_met"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_4toorden_met)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_met/metadata.json"
    title: "Metadatos de geonode:4toorden_met en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_met/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones meteorologicas de 4to orden Bolivia_ 2014"
    alt_label:
      - "geonode:4toorden_met"
      - "geodatosbolivia_presidencia_geobolivia_geonode_4toorden_met"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_met/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12010
      sha256: "e66ba5a359694553b95d1e1051e3eae7a4b29b49c7d12c0a0dbacc6d6fb35b97"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_met/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41010
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_met/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31890
      sha256: "294bf3166f76d6b324002d1cfedf56a11d3cb3b9db053451b936aa773b72e51c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_met/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_met/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_met/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.2417, -21.8556, -61.4167, -15.1953]
---

# Estaciones meteorologicas de 4to orden Bolivia_ 2014

Esta información presenta la ubicación de estaciones meteorológicas de cuarto orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorología e Hidrología (SENAMHI) con datos actualizados a mayo de 2014.

## Ficha técnica

- **Capa original:** `geonode:4toorden_met`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_4toorden_met`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_met)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 103
- **Extensión WGS84:** `[-69.2417, -21.8556, -61.4167, -15.1953]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_met/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_4toorden_met) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_met`).
[^metadata]: Metadatos de geonode:4toorden_met en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_met/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_met/datapackage.json`).
