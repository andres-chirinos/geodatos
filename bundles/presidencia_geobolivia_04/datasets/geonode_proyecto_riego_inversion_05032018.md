---
type: "Dataset"
title: "Proyectos de Riego_ Bolivia 2018"
description: "El mapa muestra la distribución de los proyectos de riego en el territorio nacional, actualizados hasta marzo del 2018, elaborados por el Viceministerio de Recursos Hídricos y Riego (VRHR), presenta un total de 1398 proyectos de tipo: Microriego y Riego, escala 1:250.000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_riego_inversion_05032018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyecto_riego_inversion_05032018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_riego_inversion_05032018/metadata.json"
    title: "Metadatos de geonode:proyecto_riego_inversion_05032018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_riego_inversion_05032018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos de Riego_ Bolivia 2018"
    alt_label:
      - "geonode:proyecto_riego_inversion_05032018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyecto_riego_inversion_05032018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_riego_inversion_05032018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 107096
      sha256: "0f1bf71627aaadd208ac615f6f023622f53604b2cadf0c79e3cd9bfa6f11801c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_riego_inversion_05032018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 683076
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_riego_inversion_05032018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59144
      sha256: "048d4d61ef6ec976677800fed27860684ad56b191a70d26161271e3c654ee1fb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_riego_inversion_05032018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_riego_inversion_05032018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_riego_inversion_05032018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.530126, -22.705939, -61.807933, -14.796682]
---

# Proyectos de Riego_ Bolivia 2018

El mapa muestra la distribución de los proyectos de riego en el territorio nacional, actualizados hasta marzo del 2018, elaborados por el Viceministerio de Recursos Hídricos y Riego (VRHR), presenta un total de 1398 proyectos de tipo: Microriego y Riego, escala 1:250.000.

## Ficha técnica

- **Capa original:** `geonode:proyecto_riego_inversion_05032018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyecto_riego_inversion_05032018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_riego_inversion_05032018)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1398
- **Extensión WGS84:** `[-69.530126, -22.705939, -61.807933, -14.796682]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_riego_inversion_05032018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyecto_riego_inversion_05032018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_riego_inversion_05032018`).
[^metadata]: Metadatos de geonode:proyecto_riego_inversion_05032018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_riego_inversion_05032018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_riego_inversion_05032018/datapackage.json`).
