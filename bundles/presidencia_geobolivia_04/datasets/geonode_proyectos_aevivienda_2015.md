---
type: "Dataset"
title: "Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto_ 2015."
description: "Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aevivienda_2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aevivienda_2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aevivienda_2015/metadata.json"
    title: "Metadatos de geonode:proyectos_aevivienda_2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aevivienda_2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto_ 2015."
    alt_label:
      - "geonode:proyectos_aevivienda_2015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aevivienda_2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aevivienda_2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23619
      sha256: "2424a4bb8374d75365f18d8c5888d6673baac12277db5c8d24ca4569783ad320"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aevivienda_2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 120185
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aevivienda_2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32610
      sha256: "bfcf3b27b0ee8b3cc73bc5a15fb845a0278713fd7ee4cf3b9b0e63c4453c3caa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aevivienda_2015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aevivienda_2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aevivienda_2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.252054, -22.016157, -58.613773, -10.822778]
---

# Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto_ 2015.

Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto.

## Ficha técnica

- **Capa original:** `geonode:proyectos_aevivienda_2015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aevivienda_2015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aevivienda_2015)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 241
- **Extensión WGS84:** `[-69.252054, -22.016157, -58.613773, -10.822778]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aevivienda_2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aevivienda_2015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aevivienda_2015`).
[^metadata]: Metadatos de geonode:proyectos_aevivienda_2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aevivienda_2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aevivienda_2015/datapackage.json`).
