---
type: "Dataset"
title: "Iglesias y parroquias ubicadas en las ciudades de La Paz y El Alto, Departamento de La Paz"
description: "El mapa muestra las iglesias y parroquias que se hallan ubicadas en las ciudades de La Paz y El Alto, departamento de La Paz."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_iglesias_lpz_elalto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_iglesias_lpz_elalto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iglesias_lpz_elalto/metadata.json"
    title: "Metadatos de geonode:iglesias_lpz_elalto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iglesias_lpz_elalto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Iglesias y parroquias ubicadas en las ciudades de La Paz y El Alto, Departamento de La Paz"
    alt_label:
      - "geonode:iglesias_lpz_elalto"
      - "geodatosbolivia_presidencia_geobolivia_geonode_iglesias_lpz_elalto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_iglesias_lpz_elalto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13604
      sha256: "08ede69920e17fb55474e35318188b7b00ad786c049223c5be1982f468a8655f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_iglesias_lpz_elalto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44082
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_iglesias_lpz_elalto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25302
      sha256: "7fcd28cff1723aab7787f4eeb4f1cd3802596b771eb48fa6c7bf199730a71686"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iglesias_lpz_elalto/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iglesias_lpz_elalto/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iglesias_lpz_elalto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.252817, -16.567642, -68.039237, -16.4584]
---

# Iglesias y parroquias ubicadas en las ciudades de La Paz y El Alto, Departamento de La Paz

El mapa muestra las iglesias y parroquias que se hallan ubicadas en las ciudades de La Paz y El Alto, departamento de La Paz.

## Ficha técnica

- **Capa original:** `geonode:iglesias_lpz_elalto`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_iglesias_lpz_elalto`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_iglesias_lpz_elalto)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 155
- **Extensión WGS84:** `[-68.252817, -16.567642, -68.039237, -16.4584]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iglesias_lpz_elalto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_iglesias_lpz_elalto) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_iglesias_lpz_elalto`).
[^metadata]: Metadatos de geonode:iglesias_lpz_elalto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iglesias_lpz_elalto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iglesias_lpz_elalto/datapackage.json`).
