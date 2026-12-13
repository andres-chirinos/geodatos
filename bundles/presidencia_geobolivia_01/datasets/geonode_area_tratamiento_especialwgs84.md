---
type: "Dataset"
title: "Mapa de Área de Tratamiento Especial en el Municipio de La Paz"
description: "El mapa presenta información sobre el área donde existe tratamiento espacial en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_tratamiento_especialwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_tratamiento_especialwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_tratamiento_especialwgs84/metadata.json"
    title: "Metadatos de geonode:area_tratamiento_especialwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_tratamiento_especialwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Área de Tratamiento Especial en el Municipio de La Paz"
    alt_label:
      - "geonode:area_tratamiento_especialwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_area_tratamiento_especialwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_tratamiento_especialwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 44253
      sha256: "a9de4cd557b3489e7a4a607c7a542acb770180f197eb5082f26fece8288ed217"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_tratamiento_especialwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 81355
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_tratamiento_especialwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31203
      sha256: "a00e566780d180cbb34a2098b6475379813428c101c1c36482e4f3ecb5df2039"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_tratamiento_especialwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_tratamiento_especialwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_tratamiento_especialwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16335, -16.542821, -68.013044, -16.388865]
---

# Mapa de Área de Tratamiento Especial en el Municipio de La Paz

El mapa presenta información sobre el área donde existe tratamiento espacial en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:area_tratamiento_especialwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_area_tratamiento_especialwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_tratamiento_especialwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.16335, -16.542821, -68.013044, -16.388865]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_tratamiento_especialwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_tratamiento_especialwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_tratamiento_especialwgs84`).
[^metadata]: Metadatos de geonode:area_tratamiento_especialwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_tratamiento_especialwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_tratamiento_especialwgs84/datapackage.json`).
