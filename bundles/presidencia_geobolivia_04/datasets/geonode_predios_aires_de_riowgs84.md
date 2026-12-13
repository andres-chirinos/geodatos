---
type: "Dataset"
title: "Mapa de Predios con Aires de Rio en el Municipio de La Paz"
description: "El mapa presenta información espacial de predios con aires de rio en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_predios_aires_de_riowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_predios_aires_de_riowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios_aires_de_riowgs84/metadata.json"
    title: "Metadatos de geonode:predios_aires_de_riowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios_aires_de_riowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Predios con Aires de Rio en el Municipio de La Paz"
    alt_label:
      - "geonode:predios_aires_de_riowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_predios_aires_de_riowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_predios_aires_de_riowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 442585
      sha256: "063e4efd98c1780ec6bebedcbea0f70c798deb4111814a005f172966941ee329"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_predios_aires_de_riowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1222309
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_predios_aires_de_riowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 201697
      sha256: "b26dbdbe0de4810424544de451d8c7cd8e47cadf40936b3e30ec8f0d462ea48f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios_aires_de_riowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios_aires_de_riowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios_aires_de_riowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167531, -16.562389, -68.029351, -16.432704]
---

# Mapa de Predios con Aires de Rio en el Municipio de La Paz

El mapa presenta información espacial de predios con aires de rio en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:predios_aires_de_riowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_predios_aires_de_riowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_predios_aires_de_riowgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1578
- **Extensión WGS84:** `[-68.167531, -16.562389, -68.029351, -16.432704]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios_aires_de_riowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_predios_aires_de_riowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_predios_aires_de_riowgs84`).
[^metadata]: Metadatos de geonode:predios_aires_de_riowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios_aires_de_riowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_predios_aires_de_riowgs84/datapackage.json`).
