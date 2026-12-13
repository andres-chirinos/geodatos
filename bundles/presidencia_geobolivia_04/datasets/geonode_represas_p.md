---
type: "Dataset"
title: "Localización de las represas de agua de la empresa de EPSAS en las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa representa la localización de las represas de agua de la empresa EPSAS.(Empresa Pública Social de Agua y Saneamiento) cuya importancia es decisiva en la agricultura bajo riego, servicios de agua potable, generación de energía hidroeléctrica, etc. Elaborado por el Programa Andino de formac…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_represas_p"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_represas_p)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_represas_p/metadata.json"
    title: "Metadatos de geonode:represas_p en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_represas_p/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de las represas de agua de la empresa de EPSAS en las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:represas_p"
      - "geodatosbolivia_presidencia_geobolivia_geonode_represas_p"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_represas_p/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2972
      sha256: "9bae1e379f0b1347208ef62f6b567d414d998060285d10116ebfde3246846b28"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_represas_p/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3418
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_represas_p/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19121
      sha256: "7fbc5a13fc1c81ca662f62084205e0a5170941a7751df019edcc9b8d8fddd993"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_represas_p/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_represas_p/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_represas_p/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.252512, -16.449036, -67.949764, -16.20688]
---

# Localización de las represas de agua de la empresa de EPSAS en las ciudades de La Paz y El Alto_ 2011

Este mapa representa la localización de las represas de agua de la empresa EPSAS.(Empresa Pública Social de Agua y Saneamiento) cuya importancia es decisiva en la agricultura bajo riego, servicios de agua potable, generación de energía hidroeléctrica, etc. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:represas_p`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_represas_p`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_represas_p)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.252512, -16.449036, -67.949764, -16.20688]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_represas_p/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_represas_p) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_represas_p`).
[^metadata]: Metadatos de geonode:represas_p en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_represas_p/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_represas_p/datapackage.json`).
