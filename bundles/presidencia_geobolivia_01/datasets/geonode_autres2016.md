---
type: "Dataset"
title: "Autorizaciones Transitorias Especiales Bolivia - ABT_ 2016"
description: "El mapa contiene las superficies otorgadas por la ABT a personas individuales o colectivas para el derecho exclusivo de aprovechamiento de recursos forestales en un área específicamente delimitada de tierras fiscales"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_autres2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_autres2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_autres2016/metadata.json"
    title: "Metadatos de geonode:autres2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_autres2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Autorizaciones Transitorias Especiales Bolivia - ABT_ 2016"
    alt_label:
      - "geonode:autres2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_autres2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_autres2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 71637
      sha256: "a85b374ae244b55ee12c96364e19f77c6e1d70c0541e67db77bb3babbf6261e2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_autres2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 164950
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_autres2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45249
      sha256: "cf22bdc5f167deb6bcc2b7a07fb5d87789e1f873815aaef65d9f8aacb50f7e8a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_autres2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_autres2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_autres2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.457785, -22.21489, -57.758788, -9.794181]
---

# Autorizaciones Transitorias Especiales Bolivia - ABT_ 2016

El mapa contiene las superficies otorgadas por la ABT a personas individuales o colectivas para el derecho exclusivo de aprovechamiento de recursos forestales en un área específicamente delimitada de tierras fiscales

## Ficha técnica

- **Capa original:** `geonode:autres2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_autres2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_autres2016)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 96
- **Extensión WGS84:** `[-69.457785, -22.21489, -57.758788, -9.794181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_autres2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_autres2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_autres2016`).
[^metadata]: Metadatos de geonode:autres2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_autres2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_autres2016/datapackage.json`).
