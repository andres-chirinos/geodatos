---
type: "Dataset"
title: "Instrumentos de Administración y Ordenamiento Territorial del Área Rural del Municipio de La Paz"
description: "EL mapa presenta información espacial de la localización de proyectos, donde se esta aplicando Instrumentos de Administración y Ordenamiento Territorial del Área Rural del Municipio de La Paz Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pias_ruraleswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pias_ruraleswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pias_ruraleswgs84/metadata.json"
    title: "Metadatos de geonode:pias_ruraleswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pias_ruraleswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Instrumentos de Administración y Ordenamiento Territorial del Área Rural del Municipio de La Paz"
    alt_label:
      - "geonode:pias_ruraleswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pias_ruraleswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pias_ruraleswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18056
      sha256: "879dd7178bbd8d6eeb0ead360ffff9979d13c220ee487b785e7da38a04288fca"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pias_ruraleswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30633
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pias_ruraleswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26924
      sha256: "430bf436e461a38803fe004d8f2e70c796fcaff769dc5cde5313c6a2721d10e7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pias_ruraleswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pias_ruraleswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pias_ruraleswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.138996, -16.309748, -67.664421, -15.676854]
---

# Instrumentos de Administración y Ordenamiento Territorial del Área Rural del Municipio de La Paz

EL mapa presenta información espacial de la localización de proyectos, donde se esta aplicando Instrumentos de Administración y Ordenamiento Territorial del Área Rural del Municipio de La Paz Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:pias_ruraleswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pias_ruraleswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pias_ruraleswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.138996, -16.309748, -67.664421, -15.676854]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pias_ruraleswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pias_ruraleswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pias_ruraleswgs84`).
[^metadata]: Metadatos de geonode:pias_ruraleswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pias_ruraleswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pias_ruraleswgs84/datapackage.json`).
