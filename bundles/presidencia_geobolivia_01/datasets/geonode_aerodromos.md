---
type: "Dataset"
title: "Mapa de aerodromos de Bolivia - AASANA 2013"
description: "Este mapa presenta la distribución espacial del conjunto de aeródromos (pistas y aeropuertos) que se encuentran en territorio Boliviano y son administrados por AASANA, tomando en cuenta que un aeródromo es un área definida por una pista, edificaciones, instalaciones y equipos, destinados total o pa…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aerodromos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos/metadata.json"
    title: "Metadatos de geonode:aerodromos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de aerodromos de Bolivia - AASANA 2013"
    alt_label:
      - "geonode:aerodromos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aerodromos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6921
      sha256: "1fd2d9282533b9267d3c14d669dd20158d9dfb32b1c255372918f89e3c0741c9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15745
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21856
      sha256: "f68e33677f214d5a727119620d810fcb7da415178160f64d7ce6a530810d5332"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.095556, -22.770556, -57.823889, -10.888889]
---

# Mapa de aerodromos de Bolivia - AASANA 2013

Este mapa presenta la distribución espacial del conjunto de aeródromos (pistas y aeropuertos) que se encuentran en territorio Boliviano y son administrados por AASANA, tomando en cuenta que un aeródromo es un área definida por una pista, edificaciones, instalaciones y equipos, destinados total o parcialmente a la llegada, partida o movimiento de aeronaves, en este caso se diferencian los mismos entre internacionales y nacionales. Elaborado por la Administración de Aeropuertos y Servicios Auxiliares a la Navegación Aérea (AASANA) con datos actualizados a marzo de 2013.

## Ficha técnica

- **Capa original:** `geonode:aerodromos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aerodromos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-69.095556, -22.770556, -57.823889, -10.888889]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aerodromos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos`).
[^metadata]: Metadatos de geonode:aerodromos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos/datapackage.json`).
