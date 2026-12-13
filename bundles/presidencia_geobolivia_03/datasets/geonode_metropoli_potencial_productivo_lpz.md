---
type: "Dataset"
title: "Mapa Potencial Productivo de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
description: "Conocer las potencialidades productivas que tiene la Región Metropolitana del Departamento de La Paz permite establecer el uso que se puede dar al territorio con el fin de buscar mayor eficacia y eficiencia en los procesos de toma de decisión para la implementación de planes, programas y proyectos…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_potencial_productivo_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_potencial_productivo_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_potencial_productivo_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_potencial_productivo_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_potencial_productivo_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Potencial Productivo de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
    alt_label:
      - "geonode:metropoli_potencial_productivo_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_potencial_productivo_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_potencial_productivo_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 530855
      sha256: "67d36602a40ccfea723f0a8887e8133528ab1c90297ff8d5e9981321f42fff7b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_potencial_productivo_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1573278
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_potencial_productivo_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 331977
      sha256: "15fb2b612218018bd05b1839fee9da552fc80796f363309f95f491f1bc62cacd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_potencial_productivo_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_potencial_productivo_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_potencial_productivo_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.72852, -16.917103, -67.619307, -15.496734]
---

# Mapa Potencial Productivo de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017

Conocer las potencialidades productivas que tiene la Región Metropolitana del Departamento de La Paz permite establecer el uso que se puede dar al territorio con el fin de buscar mayor eficacia y eficiencia en los procesos de toma de decisión para la implementación de planes, programas y proyectos de desarrollo. El mapa presenta quince (15) categorías de potencialidades productivas: Forestal Maderable, Forestal Limitado, Pastoreo Limitado, Pastoreo Extensivo, Agropecuario, Explotación de Yacimientos Mineros, Cultivos Agrícolas Mercado Local, Cultivos Agrícolas, Área Metropolitana, Agropecuario Limitado, Cultivos Industriales y de Consumo, Turístico Escénico, Andinismo, Aprovechamiento Forrajero, Piscícola y Captación de Agua. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_potencial_productivo_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_potencial_productivo_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_potencial_productivo_lpz)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-68.72852, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_potencial_productivo_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_potencial_productivo_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_potencial_productivo_lpz`).
[^metadata]: Metadatos de geonode:metropoli_potencial_productivo_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_potencial_productivo_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_potencial_productivo_lpz/datapackage.json`).
