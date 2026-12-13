---
type: "Dataset"
title: "Mapa Establecimientos de Salud Municipio El Alto 2015"
description: "Este mapa muestra la distribución de los establecimientos de salud en el Municipio de El Alto. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_establec_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_establec_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_establec_salud/metadata.json"
    title: "Metadatos de geonode:elalto_establec_salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_establec_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Establecimientos de Salud Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_establec_salud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_establec_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_establec_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15374
      sha256: "e5b699157ea669d2ad2a6aefbce468f3c7e6ba5b71e2b8f222a179af88d775fa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_establec_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39094
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_establec_salud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27334
      sha256: "706d9c42fc90f0c5c5bf11723dcd39281be73de8c5ae73d9548ef67eba7a164f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_establec_salud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_establec_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_establec_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.278438, -16.624379, -68.150747, -16.457855]
---

# Mapa Establecimientos de Salud Municipio El Alto 2015

Este mapa muestra la distribución de los establecimientos de salud en el Municipio de El Alto. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_establec_salud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_establec_salud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_establec_salud)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-68.278438, -16.624379, -68.150747, -16.457855]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_establec_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_establec_salud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_establec_salud`).
[^metadata]: Metadatos de geonode:elalto_establec_salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_establec_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_establec_salud/datapackage.json`).
