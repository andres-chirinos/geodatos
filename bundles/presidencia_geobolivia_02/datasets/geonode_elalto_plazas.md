---
type: "Dataset"
title: "Mapa Plazas del Municipio El Alto 2015"
description: "La información geográfica muestra la ubicación y caracteristicas de los Plazas del Municipio de El Alto, con sistema de referencia WGS84, proyeccion UTM Zona 19Sur a escala 1:1000. Obtenida a traves de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto ge…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_plazas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_plazas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_plazas/metadata.json"
    title: "Metadatos de geonode:elalto_plazas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_plazas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Plazas del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_plazas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_plazas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_plazas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 83889
      sha256: "8e7b4547dbd887aa417b79762d38c4e89ba9f2dac31b80602bb970d3c93e399e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_plazas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 242237
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_plazas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52022
      sha256: "9b8934285583e96b0cba2dc256ad8b931452fa18c3d852e4a110290a5cc4a044"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_plazas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_plazas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_plazas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.247813, -16.568107, -68.145548, -16.460429]
---

# Mapa Plazas del Municipio El Alto 2015

La información geográfica muestra la ubicación y caracteristicas de los Plazas del Municipio de El Alto, con sistema de referencia  WGS84, proyeccion UTM Zona 19Sur a escala 1:1000. Obtenida a traves de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_plazas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_plazas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_plazas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 292
- **Extensión WGS84:** `[-68.247813, -16.568107, -68.145548, -16.460429]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_plazas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_plazas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_plazas`).
[^metadata]: Metadatos de geonode:elalto_plazas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_plazas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_plazas/datapackage.json`).
