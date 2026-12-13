---
type: "Dataset"
title: "Mapa de Cobertura de Agua Potable en el Área Urbana del Municipio de La Paz"
description: "El mapa presenta información de la cobertura de la red de agua potable en el Municipio de La Paz, de acuerdo a información proporcionada por la Empresa Pública Social de Agua y Saneamiento (EPSAS), que toma en cuenta tanto a las redes de alta presión, diámetros mayores de distribución de diferentes…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agua_potablewgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agua_potablewgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agua_potablewgs84/metadata.json"
    title: "Metadatos de geonode:agua_potablewgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agua_potablewgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Cobertura de Agua Potable en el Área Urbana del Municipio de La Paz"
    alt_label:
      - "geonode:agua_potablewgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_agua_potablewgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agua_potablewgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 169511
      sha256: "637ea9b01f0738d7ac420040ea4b695a206597d00db4112615c4444e342be937"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agua_potablewgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 369875
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agua_potablewgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83314
      sha256: "26ddcc1a7a78999b1d85100cce178d9cd579fee758c84b7788a797226249e8dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agua_potablewgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agua_potablewgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agua_potablewgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171021, -16.601641, -68.019487, -16.436977]
---

# Mapa de Cobertura de Agua Potable en el Área Urbana del Municipio de La Paz

El mapa presenta información de la cobertura de la red de agua potable en el Municipio de La Paz, de acuerdo a información proporcionada por la Empresa Pública Social de Agua y Saneamiento (EPSAS), que toma en cuenta tanto a las redes de alta presión, diámetros mayores de distribución de diferentes diámetros que están en operación, tomado como referencia el año 2012. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:agua_potablewgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_agua_potablewgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agua_potablewgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-68.171021, -16.601641, -68.019487, -16.436977]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agua_potablewgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agua_potablewgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agua_potablewgs84`).
[^metadata]: Metadatos de geonode:agua_potablewgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agua_potablewgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agua_potablewgs84/datapackage.json`).
