---
type: "Dataset"
title: "Densidad Salud del Municipio de La Paz"
description: "Información geoespacial de la densidad de salud, relacionado con los establecimientos de salud (Hospitales, centros, postas de salud) en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_saludwgs84_064b17e7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_saludwgs84_064b17e7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_saludwgs84_064b17e7/metadata.json"
    title: "Metadatos de geonode:densidad_saludwgs84_064b17e7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_saludwgs84_064b17e7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Densidad Salud del Municipio de La Paz"
    alt_label:
      - "geonode:densidad_saludwgs84_064b17e7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_densidad_saludwgs84_064b17e7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_saludwgs84_064b17e7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30646
      sha256: "c4b953e3738c445101691fce69e558926fd68a787cee39661b4af6e67fac637a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_saludwgs84_064b17e7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 152374
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_saludwgs84_064b17e7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52248
      sha256: "2bfd48c8df803659750e48fccc3e9769d791ff8eefd8a3dbff6115265c78f8ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_saludwgs84_064b17e7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_saludwgs84_064b17e7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_saludwgs84_064b17e7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16794, -16.572875, -68.045047, -16.103239]
---

# Densidad Salud del Municipio de La Paz

Información geoespacial de la densidad de salud, relacionado con los establecimientos de salud (Hospitales, centros, postas de salud) en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:densidad_saludwgs84_064b17e7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_densidad_saludwgs84_064b17e7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_saludwgs84_064b17e7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 258
- **Extensión WGS84:** `[-68.16794, -16.572875, -68.045047, -16.103239]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_saludwgs84_064b17e7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_saludwgs84_064b17e7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_saludwgs84_064b17e7`).
[^metadata]: Metadatos de geonode:densidad_saludwgs84_064b17e7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_saludwgs84_064b17e7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_saludwgs84_064b17e7/datapackage.json`).
