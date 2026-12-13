---
type: "Dataset"
title: "Mapa Inadecuados Materiales de la Vivienda Región Metropolitana del Departamento de La Paz, Bolivia 2017"
description: "La categoría denominada \"inadecuados materiales de la vivienda\" y se presenta cuando la población reside en viviendas con pisos de tierra, paredes de adobe no revocado, tapial, piedra, caña, palma y/o techos de paja, caña, palma u otros materiales de desecho. Es así, que en promedio 43,5% de las vi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_material_vivienda_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_material_vivienda_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_material_vivienda_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_material_vivienda_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_material_vivienda_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Inadecuados Materiales de la Vivienda Región Metropolitana del Departamento de La Paz, Bolivia 2017"
    alt_label:
      - "geonode:metropoli_material_vivienda_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_material_vivienda_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_material_vivienda_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 119851
      sha256: "efa0fbf6e6ffc041d8bc4368186ded28249647e9621a040e88f861f370e76898"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_material_vivienda_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 287790
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_material_vivienda_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63708
      sha256: "2837bdb7e88f01b7af2120a8ec316258b1249b1f12d7b155ba11fc0154ff8a2e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_material_vivienda_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_material_vivienda_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_material_vivienda_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Mapa Inadecuados Materiales de la Vivienda Región Metropolitana del Departamento de La Paz, Bolivia 2017

La categoría denominada "inadecuados materiales de la vivienda" y se presenta cuando la población reside en viviendas con pisos de tierra, paredes de adobe no revocado, tapial, piedra, caña, palma y/o techos de paja, caña, palma u otros materiales de desecho.  Es así, que en promedio 43,5% de las viviendas de la Región Metropolitana del Departamento de La Paz presentan materiales de construcción de la vivienda no adecuados.  El Municipio con mayor carencia es Pucarani (75% de sus viviendas no tienen materiales adecuados).  Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_material_vivienda_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_material_vivienda_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_material_vivienda_lpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_material_vivienda_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_material_vivienda_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_material_vivienda_lpz`).
[^metadata]: Metadatos de geonode:metropoli_material_vivienda_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_material_vivienda_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_material_vivienda_lpz/datapackage.json`).
