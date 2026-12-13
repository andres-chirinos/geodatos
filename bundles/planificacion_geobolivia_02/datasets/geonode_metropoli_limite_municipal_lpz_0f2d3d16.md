---
type: "Dataset"
title: "Municipios que conforman la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "Información geoespacial de los 8 municipios que conforman la Región Metropolitana del Departamento de La Paz: Laja, Pucarani, Viacha, Palca, Mecapaca, Achocalla, El Alto y La Paz. Actúa como un territorio con unidad histórica geográfica, cultural y económica donde las actividades cotidianas que se…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_limite_municipal_lpz_0f2d3d16"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_limite_municipal_lpz_0f2d3d16)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_limite_municipal_lpz_0f2d3d16/metadata.json"
    title: "Metadatos de geonode:metropoli_limite_municipal_lpz_0f2d3d16 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_limite_municipal_lpz_0f2d3d16/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios que conforman la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_limite_municipal_lpz_0f2d3d16"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_limite_municipal_lpz_0f2d3d16"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_limite_municipal_lpz_0f2d3d16/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 86586
      sha256: "3cb113a4ca832861ca76959d37db3af742317f3aedab579c2bcebdd112a8adf6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_limite_municipal_lpz_0f2d3d16/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 290901
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_limite_municipal_lpz_0f2d3d16/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50488
      sha256: "bd7e661c889b78892f0225cc3d97ef7a91992fa5c96353ffffc2720d4b14fe0d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_limite_municipal_lpz_0f2d3d16/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_limite_municipal_lpz_0f2d3d16/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_limite_municipal_lpz_0f2d3d16/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Municipios que conforman la Región Metropolitana del Departamento de La Paz, Bolivia (2017)

Información geoespacial de los 8 municipios que conforman la Región Metropolitana del Departamento de La Paz: Laja, Pucarani, Viacha, Palca, Mecapaca, Achocalla, El Alto y La Paz. Actúa como un territorio con unidad histórica geográfica, cultural y económica donde las actividades cotidianas que se producen articulan sus relaciones funcionales (empleo, producción, transporte, comunicaciones, infraestructura, servicios, educación, salud, gestión pública, etc.) construyendo una nueva realidad espacial. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017. Los límites de la región son de carácter netamente referencial y no son válidos para otros fines.

## Ficha técnica

- **Capa original:** `geonode:metropoli_limite_municipal_lpz_0f2d3d16`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_limite_municipal_lpz_0f2d3d16`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_limite_municipal_lpz_0f2d3d16)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_limite_municipal_lpz_0f2d3d16/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_limite_municipal_lpz_0f2d3d16) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_limite_municipal_lpz_0f2d3d16`).
[^metadata]: Metadatos de geonode:metropoli_limite_municipal_lpz_0f2d3d16 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_limite_municipal_lpz_0f2d3d16/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_limite_municipal_lpz_0f2d3d16/datapackage.json`).
