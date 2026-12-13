---
type: "Dataset"
title: "Zonas referenciales (estructura de barrios)"
description: "Estructura de barrios Consejo"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas/metadata.json"
    title: "Metadatos de lapaz:nombre_zonas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas referenciales (estructura de barrios)"
    alt_label:
      - "lapaz:nombre_zonas"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8087
      sha256: "ef05847d425495eb8b8d0a2877159e61c1c3b73ae88412583f160a5b4ed548bc"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26196
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23679
      sha256: "16dea6fd29dea2fe913d2c1b068b289fbf9641269fec4708b35c517129b813cb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166957, -16.597028, -68.02996, -16.445331]
---

# Zonas referenciales (estructura de barrios)

Estructura de barrios Consejo

## Ficha técnica

- **Capa original:** `lapaz:nombre_zonas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 118
- **Extensión WGS84:** `[-68.166957, -16.597028, -68.02996, -16.445331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas`).
[^metadata]: Metadatos de lapaz:nombre_zonas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas/datapackage.json`).
