---
type: "Dataset"
title: "Aeródromos de Bolivia - AASANA (2013)"
description: "Información geoespacial de la distribución espacial del conjunto de aeródromos (pistas y aeropuertos) que se encuentran en territorio Boliviano y son administrados por AASANA, tomando en cuenta que un aeródromo es un área definida por una pista, edificaciones, instalaciones y equipos, destinados to…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aerodromos_f5a9758a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aerodromos_f5a9758a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aerodromos_f5a9758a/metadata.json"
    title: "Metadatos de geonode:aerodromos_f5a9758a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aerodromos_f5a9758a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aeródromos de Bolivia - AASANA (2013)"
    alt_label:
      - "geonode:aerodromos_f5a9758a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aerodromos_f5a9758a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aerodromos_f5a9758a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6979
      sha256: "f21fbc324ca8c2225ad6f0c1d78338dd34f4288204fa74ac01ebc7f86362245c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aerodromos_f5a9758a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16230
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aerodromos_f5a9758a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21856
      sha256: "f68e33677f214d5a727119620d810fcb7da415178160f64d7ce6a530810d5332"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aerodromos_f5a9758a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aerodromos_f5a9758a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aerodromos_f5a9758a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.095556, -22.770556, -57.823889, -10.888889]
---

# Aeródromos de Bolivia - AASANA (2013)

Información geoespacial de la distribución espacial del conjunto de aeródromos (pistas y aeropuertos) que se encuentran en territorio Boliviano y son administrados por AASANA, tomando en cuenta que un aeródromo es un área definida por una pista, edificaciones, instalaciones y equipos, destinados total o parcialmente a la llegada, partida o movimiento de aeronaves, en este caso se diferencian los mismos entre internacionales y nacionales. Elaborado por la Administración de Aeropuertos y Servicios Auxiliares a la Navegación Aérea (AASANA) con datos actualizados a marzo de 2013.

## Ficha técnica

- **Capa original:** `geonode:aerodromos_f5a9758a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aerodromos_f5a9758a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aerodromos_f5a9758a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-69.095556, -22.770556, -57.823889, -10.888889]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aerodromos_f5a9758a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aerodromos_f5a9758a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aerodromos_f5a9758a`).
[^metadata]: Metadatos de geonode:aerodromos_f5a9758a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aerodromos_f5a9758a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aerodromos_f5a9758a/datapackage.json`).
