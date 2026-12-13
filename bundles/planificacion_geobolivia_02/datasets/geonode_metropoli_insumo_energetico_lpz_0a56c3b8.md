---
type: "Dataset"
title: "Inadecuados Insumos Energéticos Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "La siguiente información, se presenta cuando las personas no disponen de energía eléctrica en la vivienda y/o utilizan leña, bosta, taquia, carbón o kerosén como combustibles para cocinar, elementos considerados menos apropiados para mantener el medio ambiente. De esta manera en la Región Metropoli…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_insumo_energetico_lpz_0a56c3b8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_insumo_energetico_lpz_0a56c3b8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_insumo_energetico_lpz_0a56c3b8/metadata.json"
    title: "Metadatos de geonode:metropoli_insumo_energetico_lpz_0a56c3b8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_insumo_energetico_lpz_0a56c3b8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inadecuados Insumos Energéticos Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_insumo_energetico_lpz_0a56c3b8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_insumo_energetico_lpz_0a56c3b8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_insumo_energetico_lpz_0a56c3b8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 96244
      sha256: "70ee088fee697f79bc369a057d6fa07ce270adbc1f9ad575429707dd7d46e954"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_insumo_energetico_lpz_0a56c3b8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 287892
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_insumo_energetico_lpz_0a56c3b8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63480
      sha256: "68df5583682137cd145e31e4e5b917ceb503d240db6282b0dfec0e2c24c13483"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_insumo_energetico_lpz_0a56c3b8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_insumo_energetico_lpz_0a56c3b8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_insumo_energetico_lpz_0a56c3b8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Inadecuados Insumos Energéticos Región Metropolitana del Departamento de La Paz, Bolivia (2017)

La siguiente información, se presenta cuando las personas no disponen de energía eléctrica en la vivienda y/o utilizan leña, bosta, taquia, carbón o kerosén como combustibles para cocinar, elementos considerados menos apropiados para mantener el medio ambiente. De esta manera en la Región Metropolitana del Departamento de La Paz, en promedio 36,1% de los hogares presenta inadecuados insumos energéticos, sin embargo los Municipios de Laja y Palca tienes tres de cada cuatro afectados en cuanto a insumos energéticos. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_insumo_energetico_lpz_0a56c3b8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_insumo_energetico_lpz_0a56c3b8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_insumo_energetico_lpz_0a56c3b8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_insumo_energetico_lpz_0a56c3b8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_insumo_energetico_lpz_0a56c3b8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_insumo_energetico_lpz_0a56c3b8`).
[^metadata]: Metadatos de geonode:metropoli_insumo_energetico_lpz_0a56c3b8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_insumo_energetico_lpz_0a56c3b8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_insumo_energetico_lpz_0a56c3b8/datapackage.json`).
