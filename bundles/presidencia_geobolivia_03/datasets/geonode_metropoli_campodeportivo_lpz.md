---
type: "Dataset"
title: "Mapa Campos Deportivos de la Región Metropolitana del Departamento de La Paz, Bolivia 2017"
description: "En la Región Metropolitana del Departamento de La Paz, se cuenta con 1.740 campos deportivos; 63,7% se encuentran en el Municipio de El Alto, 22,0% en La Paz, siendo los lugares donde existen un mayor número de campos deportivos. Asimismo, los Municipios de Palca y Laja presentan un menor número de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_campodeportivo_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_campodeportivo_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_campodeportivo_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_campodeportivo_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_campodeportivo_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Campos Deportivos de la Región Metropolitana del Departamento de La Paz, Bolivia 2017"
    alt_label:
      - "geonode:metropoli_campodeportivo_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_campodeportivo_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_campodeportivo_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3200
      sha256: "9876164a58a2e0b11e674fb82db6895df9d635d1165979bc17dfe82125d5b2de"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_campodeportivo_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2652
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_campodeportivo_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20135
      sha256: "aa9de499b9eea2d7fcab676d9253514459cc49764be45ed68bb89c13a7915d80"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_campodeportivo_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_campodeportivo_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_campodeportivo_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.476905, -16.665292, -67.952243, -16.398871]
---

# Mapa Campos Deportivos de la Región Metropolitana del Departamento de La Paz, Bolivia 2017

En la Región Metropolitana del Departamento de La Paz, se cuenta con 1.740 campos deportivos; 63,7% se encuentran en el Municipio de El Alto, 22,0% en La Paz, siendo los lugares donde existen un mayor número de campos deportivos. Asimismo, los Municipios de Palca y Laja presentan un menor número de instalaciones deportivas 0,5 y 0,2% respectivamente. Se establece que existe 1 escenario deportivo por cada 1.053 personas aproximadamente, de un total 1.831.350 habitantes. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_campodeportivo_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_campodeportivo_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_campodeportivo_lpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.476905, -16.665292, -67.952243, -16.398871]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_campodeportivo_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_campodeportivo_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_campodeportivo_lpz`).
[^metadata]: Metadatos de geonode:metropoli_campodeportivo_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_campodeportivo_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_campodeportivo_lpz/datapackage.json`).
