---
type: "Dataset"
title: "Mapa de precipitación medias anuales en Bolivia_ 2002"
description: "El presente mapa muestra seis rangos de precipitaciones medias anuales que van desde mayor a 4000mm hasta 0 a 199mm, asignados por el estudio del Balance Hídrico y el estudio de Cuencas Hidrográficas de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_mm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_mm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_mm/metadata.json"
    title: "Metadatos de geonode:precipitacion_mm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_mm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de precipitación medias anuales en Bolivia_ 2002"
    alt_label:
      - "geonode:precipitacion_mm"
      - "geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_mm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_mm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 228359
      sha256: "4f566a4140163cc77beb1450082a581c95abc23955c7c38093d79fdae89f9ae1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_mm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 460867
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_mm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 79832
      sha256: "4657dd7f167b99615c9d7db518f9fd7d4a513c01055c82b0bdccd5e7ee7c88f3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_mm/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_mm/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_mm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# Mapa de precipitación medias anuales en Bolivia_ 2002

El presente mapa muestra seis rangos de precipitaciones medias anuales que van desde mayor a 4000mm hasta 0 a 199mm, asignados por el estudio del Balance Hídrico y el estudio de Cuencas Hidrográficas de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:precipitacion_mm`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_mm`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_mm)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_mm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_mm) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_mm`).
[^metadata]: Metadatos de geonode:precipitacion_mm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_mm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_mm/datapackage.json`).
