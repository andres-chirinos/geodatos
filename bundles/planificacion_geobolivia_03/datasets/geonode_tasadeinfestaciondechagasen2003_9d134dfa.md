---
type: "Dataset"
title: "Tasa de infestacion de Chagas (en %) Bolivia (2003)"
description: "Información geoespacial de la tasa de infestación del chagas, en porcentaje por municipios, registrando una infestación mayor al 3%. Misma que se define como la división entre el número de viviendas infestadas de Chagas y el total de viviendas en las que se realizó el rociado sanitario respectivo.…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2003_9d134dfa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2003_9d134dfa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2003_9d134dfa/metadata.json"
    title: "Metadatos de geonode:tasadeinfestaciondechagasen2003_9d134dfa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2003_9d134dfa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de infestacion de Chagas (en %) Bolivia (2003)"
    alt_label:
      - "geonode:tasadeinfestaciondechagasen2003_9d134dfa"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2003_9d134dfa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2003_9d134dfa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7586746
      sha256: "a3501447bcf82ffbb1bbd382b31ef3c550642da544b47f5d74fa705a9d78e77b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2003_9d134dfa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24557621
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2003_9d134dfa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013814
      sha256: "202cb4ac8cf243c4cb54d012ca16651efb71f4b658cbdb97f179ca59597164d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2003_9d134dfa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2003_9d134dfa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2003_9d134dfa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Tasa de infestacion de Chagas (en %) Bolivia (2003)

Información geoespacial de la tasa de infestación del chagas, en porcentaje por municipios, registrando una infestación mayor al 3%. Misma que se define como la división entre el número de viviendas infestadas de Chagas y el total de viviendas en las que se realizó el rociado sanitario respectivo. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos del Programa Nacional de Control de Número total de Chagas (Ministerio de Salud y Deportes) y Proyecciones de población (Instituto Nacional de Estadística) para el año 2003.

## Ficha técnica

- **Capa original:** `geonode:tasadeinfestaciondechagasen2003_9d134dfa`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2003_9d134dfa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2003_9d134dfa)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2003_9d134dfa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2003_9d134dfa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2003_9d134dfa`).
[^metadata]: Metadatos de geonode:tasadeinfestaciondechagasen2003_9d134dfa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2003_9d134dfa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2003_9d134dfa/datapackage.json`).
