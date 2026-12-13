---
type: "Dataset"
title: "Plantilla para visualización de los 337 municipios de Bolivia_ 2010"
description: "La presente plantilla trata de mostrar los 337 polígonos que conforman los municipios, del año 2010"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_337_municipios_2010"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_337_municipios_2010)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_337_municipios_2010/metadata.json"
    title: "Metadatos de geonode:337_municipios_2010 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_337_municipios_2010/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantilla para visualización de los 337 municipios de Bolivia_ 2010"
    alt_label:
      - "geonode:337_municipios_2010"
      - "geodatosbolivia_presidencia_geobolivia_geonode_337_municipios_2010"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_337_municipios_2010/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9668762
      sha256: "5b1ee3e6833ff7350877eb7532d41a2ceef29d238af65a7d4c87983b00240a5d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_337_municipios_2010/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24897215
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_337_municipios_2010/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1917708
      sha256: "83d96ff2c9671d5865956bafffeebae4b10b9138916f81b4c82d1650b29db107"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_337_municipios_2010/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_337_municipios_2010/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_337_municipios_2010/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643061, -22.902959, -57.453238, -9.666018]
---

# Plantilla para visualización de los 337 municipios de Bolivia_ 2010

La presente plantilla trata de mostrar los 337 polígonos que conforman los municipios, del año 2010

## Ficha técnica

- **Capa original:** `geonode:337_municipios_2010`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_337_municipios_2010`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_337_municipios_2010)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 337
- **Extensión WGS84:** `[-69.643061, -22.902959, -57.453238, -9.666018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_337_municipios_2010/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_337_municipios_2010) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_337_municipios_2010`).
[^metadata]: Metadatos de geonode:337_municipios_2010 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_337_municipios_2010/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_337_municipios_2010/datapackage.json`).
