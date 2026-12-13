---
type: "Dataset"
title: "Puntos de monitoreo del Sistema de Alerta Temprana y repetidoras en el municipio de La Paz_ 2011"
description: "Este mapa muestra la distribución de los puntos de monitoreo del Sistema de Alerta Temprana (SAT) y sus estaciones repetidoras dentro del municipio de La Paz, que tiene la finalidad de prevenir los riesgos geodinámicos e hidráulicos, tiene la capacidad de proporcionar datos oportunos antes de que s…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sat"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sat)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sat/metadata.json"
    title: "Metadatos de geonode:sat en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sat/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos de monitoreo del Sistema de Alerta Temprana y repetidoras en el municipio de La Paz_ 2011"
    alt_label:
      - "geonode:sat"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sat"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sat/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5694
      sha256: "35f9629a906a4302af0619c96a7e079ce085186df36891f7d831ff4e28c257c7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sat/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12766
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sat/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23980
      sha256: "89d1255c443acd986287940dac63bf9276b82338df5ab3549403d396684ba00b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sat/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sat/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sat/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.156727, -16.549471, -68.024209, -16.426159]
---

# Puntos de monitoreo del Sistema de Alerta Temprana y repetidoras en el municipio de La Paz_ 2011

Este mapa muestra la distribución de los puntos de monitoreo del Sistema de Alerta Temprana (SAT) y sus estaciones repetidoras dentro del municipio de La Paz, que tiene la finalidad de prevenir los riesgos geodinámicos e hidráulicos, tiene la capacidad de proporcionar datos oportunos antes de que se produzcan inundaciones y deslizamiento de suelos, producto de los fenómenos naturales, asumiendo acciones inmediatas. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:sat`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sat`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sat)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-68.156727, -16.549471, -68.024209, -16.426159]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sat/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sat) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sat`).
[^metadata]: Metadatos de geonode:sat en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sat/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sat/datapackage.json`).
