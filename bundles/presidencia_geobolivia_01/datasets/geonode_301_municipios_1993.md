---
type: "Dataset"
title: "Plantilla para visualización de los 301 municipios de Bolivia el año 1993"
description: "La presente plantilla trata de mostrar los 301 polígonos que conforman los municipios, la información base fue del Ministerio de Autonomías del año 1993."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_301_municipios_1993"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_301_municipios_1993)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_301_municipios_1993/metadata.json"
    title: "Metadatos de geonode:301_municipios_1993 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_301_municipios_1993/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantilla para visualización de los 301 municipios de Bolivia el año 1993"
    alt_label:
      - "geonode:301_municipios_1993"
      - "geodatosbolivia_presidencia_geobolivia_geonode_301_municipios_1993"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_301_municipios_1993/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9490539
      sha256: "97001b2300dff79530c38b6bffd87cae229c84b396f7dd1488412f6058749d48"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_301_municipios_1993/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24162001
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_301_municipios_1993/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1949826
      sha256: "2af3f372150f1aa2eabee9dd5d254b948fb47acc36fb5e549586a783bcbc5c77"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_301_municipios_1993/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_301_municipios_1993/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_301_municipios_1993/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643758, -22.903359, -57.453443, -9.666254]
---

# Plantilla para visualización de los 301 municipios de Bolivia el año 1993

La presente plantilla trata de mostrar los 301 polígonos que conforman los municipios, la información base fue del Ministerio de Autonomías del año 1993.

## Ficha técnica

- **Capa original:** `geonode:301_municipios_1993`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_301_municipios_1993`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_301_municipios_1993)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 301
- **Extensión WGS84:** `[-69.643758, -22.903359, -57.453443, -9.666254]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_301_municipios_1993/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_301_municipios_1993) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_301_municipios_1993`).
[^metadata]: Metadatos de geonode:301_municipios_1993 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_301_municipios_1993/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_301_municipios_1993/datapackage.json`).
