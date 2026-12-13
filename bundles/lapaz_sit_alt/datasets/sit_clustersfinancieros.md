---
type: "Dataset"
title: "ClusterFinanciero"
description: "Capa vectorial sit:clustersfinancieros de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_clustersfinancieros"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_clustersfinancieros)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_clustersfinancieros/metadata.json"
    title: "Metadatos de sit:clustersfinancieros en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_clustersfinancieros/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ClusterFinanciero"
    alt_label:
      - "sit:clustersfinancieros"
      - "geodatosbolivia_lapaz_sit_alt_sit_clustersfinancieros"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_clustersfinancieros/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14079
      sha256: "ff671c4a5c29db29a03fa264b8f42bbad953d6704368d805d2dda3376e61c393"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_clustersfinancieros/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 67372
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_clustersfinancieros/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22909
      sha256: "783b40ec1a2a767bf2f7386a752a9da8ddda6ea8ba8806f9a05cce82e1587cc9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_clustersfinancieros/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_clustersfinancieros/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_clustersfinancieros/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.173036, -16.546238, -68.067585, -16.478035]
---

# ClusterFinanciero

Capa vectorial sit:clustersfinancieros de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:clustersfinancieros`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_clustersfinancieros`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_clustersfinancieros)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100
- **Extensión WGS84:** `[-68.173036, -16.546238, -68.067585, -16.478035]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_clustersfinancieros/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_clustersfinancieros) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_clustersfinancieros`).
[^metadata]: Metadatos de sit:clustersfinancieros en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_clustersfinancieros/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_clustersfinancieros/datapackage.json`).
