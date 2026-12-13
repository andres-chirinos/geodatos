---
type: "Dataset"
title: "Mapa de vias ferreas de Bolivia_ 2002"
description: "El presente mapa muestra la red ferroviaria, que fue obtenida a partir de datos proporcionados por la Empresa Nacional de Ferrocarriles (ENFE, 1996), el Viceministerio de Transportes y Comunicaciones así como el Proyecto ZONISIG. en este marco, el sistema ferroviario está compuesto por dos subsiste…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viaferro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_viaferro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viaferro/metadata.json"
    title: "Metadatos de geonode:viaferro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viaferro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de vias ferreas de Bolivia_ 2002"
    alt_label:
      - "geonode:viaferro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_viaferro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viaferro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23633
      sha256: "a9e09e2ad9c31b3e5f9b8afbe0237dff2c0afb494439f52ec51107b6df02833b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viaferro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42437
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viaferro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28366
      sha256: "f4e596799f20f9347e496e2092b820de66d48a87ddde7e06dea468b87cd34dff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viaferro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viaferro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viaferro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.46896, -22.235693, -57.667005, -16.494611]
---

# Mapa de vias ferreas de Bolivia_ 2002

El presente mapa muestra la red ferroviaria, que fue obtenida a partir de datos proporcionados por la Empresa Nacional de Ferrocarriles (ENFE, 1996), el Viceministerio de Transportes y Comunicaciones así como el Proyecto ZONISIG. en este marco, el sistema ferroviario está compuesto por dos subsistemas: El subsistema de la Red Andina y el de la Red Oriental con 2.082 y 1.383 Km. de extensión respectivamente. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo

## Ficha técnica

- **Capa original:** `geonode:viaferro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_viaferro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viaferro)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-69.46896, -22.235693, -57.667005, -16.494611]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viaferro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_viaferro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viaferro`).
[^metadata]: Metadatos de geonode:viaferro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viaferro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viaferro/datapackage.json`).
