---
type: "Dataset"
title: "Zonas de riesgo del BRGM en las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa representa las zonas de riesgo del BRGM - Bureau de Recherche Geologique et Minerie (Oficina de Investigación Geológica y Minería) en las ciudades de La Paz y El Alto. donde se observa las zonas riesgo natural, zonas sin riesgo y zonas sin ningún arreglo, proporcionando la herramienta nec…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_brgm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_brgm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_brgm/metadata.json"
    title: "Metadatos de geonode:brgm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_brgm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas de riesgo del BRGM en las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:brgm"
      - "geodatosbolivia_presidencia_geobolivia_geonode_brgm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_brgm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 969576
      sha256: "58dcd51d5b7775b541cbc6e87bbdc0bbb20fa30b9308e30e06ce2742caee3f0a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_brgm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2167077
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_brgm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 401636
      sha256: "f09f620e7e8e4f964fc39d44a4ae7c4bf4236c4a8a1e533a21b308de394335a2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_brgm/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_brgm/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_brgm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.228247, -16.670882, -68.02474, -16.445395]
---

# Zonas de riesgo del BRGM en las ciudades de La Paz y El Alto_ 2011

Este mapa representa las zonas de riesgo del BRGM - Bureau de Recherche Geologique et Minerie (Oficina de Investigación Geológica y Minería) en las ciudades de La Paz y El Alto. donde se observa las zonas riesgo natural, zonas sin riesgo y zonas sin ningún arreglo, proporcionando la herramienta necesaria, para llevar a cabo las actividades de localizar, controlar, dar seguimiento y representar en forma gráfica, los agentes generadores de riesgos. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:brgm`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_brgm`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_brgm)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.228247, -16.670882, -68.02474, -16.445395]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_brgm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_brgm) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_brgm`).
[^metadata]: Metadatos de geonode:brgm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_brgm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_brgm/datapackage.json`).
