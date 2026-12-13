---
type: "Dataset"
title: "Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
description: "El mapa muestra la región metropolitana del Departamento de La Paz, que esta conformada por ocho (8) municipios: Laja, Pucarani, Viacha, Palca, Mecapaca, Achocalla, El Alto y La Paz, posee una superficie de 7.284 kilómetros cuadrados y una población total de 1.831.350 habitantes. Actúa como un terr…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitana_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitana_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitana_lpz/metadata.json"
    title: "Metadatos de geonode:region_metropolitana_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitana_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
    alt_label:
      - "geonode:region_metropolitana_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitana_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitana_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 75799
      sha256: "b5b397c2c15d2a3c58fad73bcb73017524ae57dd02d36436adca70f70210217f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitana_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 140271
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitana_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35940
      sha256: "7062a6b28547c95c4814605266bc8e85973bb54f684a51be8c08b50c14d09d48"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitana_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitana_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitana_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Región Metropolitana del Departamento de La Paz_ Bolivia 2017

El mapa muestra la región metropolitana del Departamento de La Paz, que esta conformada por ocho (8) municipios: Laja, Pucarani, Viacha, Palca, Mecapaca, Achocalla, El Alto y La Paz, posee una superficie de 7.284 kilómetros cuadrados y una población total de 1.831.350 habitantes. Actúa como un territorio con unidad histórica, geográfica, cultural y económica donde las actividades cotidianas que se producen articulan sus relaciones funcionales (empleo, producción, transporte, comunicaciones, infraestructura, servicios, educación, salud, gestión pública, etc.) construyendo una nueva realidad espacial. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017. Los límites de la región son de carácter netamente referencial y no son válidos para otros fines.

## Ficha técnica

- **Capa original:** `geonode:region_metropolitana_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitana_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitana_lpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitana_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitana_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitana_lpz`).
[^metadata]: Metadatos de geonode:region_metropolitana_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitana_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitana_lpz/datapackage.json`).
