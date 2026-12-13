---
type: "Dataset"
title: "Caminos de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "Información geoespacial de la red caminera de la Región Metropolitana del Departamento de La Paz. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redcaminera_lpz_74111ad8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redcaminera_lpz_74111ad8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redcaminera_lpz_74111ad8/metadata.json"
    title: "Metadatos de geonode:metropoli_redcaminera_lpz_74111ad8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redcaminera_lpz_74111ad8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Caminos de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_redcaminera_lpz_74111ad8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redcaminera_lpz_74111ad8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redcaminera_lpz_74111ad8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 348941
      sha256: "e36a51178b7e8c523b74e12b1507e2c7daea02d13640b6dc6179c48255ca1b76"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redcaminera_lpz_74111ad8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1164597
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redcaminera_lpz_74111ad8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 200539
      sha256: "04e6d08e6e9421a02683d190f0b728fa61fa385fcb0a4a7d9dc4973a43c0601d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redcaminera_lpz_74111ad8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redcaminera_lpz_74111ad8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redcaminera_lpz_74111ad8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041706, -17.266633, -66.878213, -15.285056]
---

# Caminos de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)

Información geoespacial de la red caminera de la Región Metropolitana del Departamento de La Paz. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_redcaminera_lpz_74111ad8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redcaminera_lpz_74111ad8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redcaminera_lpz_74111ad8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1805
- **Extensión WGS84:** `[-69.041706, -17.266633, -66.878213, -15.285056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redcaminera_lpz_74111ad8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redcaminera_lpz_74111ad8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redcaminera_lpz_74111ad8`).
[^metadata]: Metadatos de geonode:metropoli_redcaminera_lpz_74111ad8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redcaminera_lpz_74111ad8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redcaminera_lpz_74111ad8/datapackage.json`).
