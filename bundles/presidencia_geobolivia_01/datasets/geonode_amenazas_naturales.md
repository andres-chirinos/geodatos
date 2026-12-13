---
type: "Dataset"
title: "Mapa de amenazas naturales en las ciudades de La Paz y El Alto_ 2011"
description: "El presente mapa representa polígonos que marcan los lugares amenazados por algún evento natural como inundaciones o deslizamientos, en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenazas_naturales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenazas_naturales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazas_naturales/metadata.json"
    title: "Metadatos de geonode:amenazas_naturales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazas_naturales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de amenazas naturales en las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:amenazas_naturales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_amenazas_naturales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenazas_naturales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 580118
      sha256: "a32ce74f87cba1eab7e133247073f838cd7896fed9eea35b61d27bdfe8ae02d6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenazas_naturales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1201384
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenazas_naturales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 173379
      sha256: "96736143931ec9a27c3968fd5e93209bed7711c4b8ea70cb513931f4d5c5b29e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazas_naturales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazas_naturales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazas_naturales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.252204, -16.617189, -68.018384, -16.432335]
---

# Mapa de amenazas naturales en las ciudades de La Paz y El Alto_ 2011

El presente mapa representa polígonos que marcan los lugares amenazados por algún evento natural como inundaciones o deslizamientos, en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:amenazas_naturales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_amenazas_naturales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenazas_naturales)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-68.252204, -16.617189, -68.018384, -16.432335]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazas_naturales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenazas_naturales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenazas_naturales`).
[^metadata]: Metadatos de geonode:amenazas_naturales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazas_naturales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazas_naturales/datapackage.json`).
