---
type: "Dataset"
title: "Tasa de infestación de chagas (en %) Bolivia (2006)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2006_0d647a0b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2006_0d647a0b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2006_0d647a0b/metadata.json"
    title: "Metadatos de geonode:tasadeinfestaciondechagasen2006_0d647a0b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2006_0d647a0b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de infestación de chagas (en %) Bolivia (2006)"
    alt_label:
      - "geonode:tasadeinfestaciondechagasen2006_0d647a0b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2006_0d647a0b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2006_0d647a0b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7586741
      sha256: "0e9634918e499a512c14ff3c4933e662fc698f8deb5e716b955e62bb840228ac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2006_0d647a0b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24557621
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2006_0d647a0b/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2006_0d647a0b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2006_0d647a0b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2006_0d647a0b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Tasa de infestación de chagas (en %) Bolivia (2006)

Información geoespacial de la tasa de infestación del chagas, en porcentaje por municipios, registrando una infestación mayor al 3%. Misma que se define como la división entre el número de viviendas infestadas de Chagas y el total de viviendas en las que se realizó el rociado sanitario respectivo. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos del Programa Nacional de Control de Número total de Chagas (Ministerio de Salud y Deportes) y Proyecciones de población (Instituto Nacional de Estadística).

## Ficha técnica

- **Capa original:** `geonode:tasadeinfestaciondechagasen2006_0d647a0b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2006_0d647a0b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2006_0d647a0b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2006_0d647a0b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2006_0d647a0b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasadeinfestaciondechagasen2006_0d647a0b`).
[^metadata]: Metadatos de geonode:tasadeinfestaciondechagasen2006_0d647a0b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2006_0d647a0b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeinfestaciondechagasen2006_0d647a0b/datapackage.json`).
