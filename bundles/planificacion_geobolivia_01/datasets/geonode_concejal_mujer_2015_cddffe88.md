---
type: "Dataset"
title: "Mujeres Concejalas por Departamento 2015, Bolivia"
description: "Información geoespacial del porcentaje de mujeres que son concejalas, siete departamentos tienen alto porcentaje, en relación al año 2010, fue elaborado por el Instituto Nacional de Estadística con información del Tribunal Supremo Electoral."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_concejal_mujer_2015_cddffe88"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_concejal_mujer_2015_cddffe88)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concejal_mujer_2015_cddffe88/metadata.json"
    title: "Metadatos de geonode:concejal_mujer_2015_cddffe88 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concejal_mujer_2015_cddffe88/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mujeres Concejalas por Departamento 2015, Bolivia"
    alt_label:
      - "geonode:concejal_mujer_2015_cddffe88"
      - "geodatosbolivia_planificacion_geobolivia_geonode_concejal_mujer_2015_cddffe88"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_concejal_mujer_2015_cddffe88/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450442
      sha256: "0b1e876cb2f479da13ba9c001776ca498ad6414b728fdaabf6a1a69e359ba24e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_concejal_mujer_2015_cddffe88/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248592
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_concejal_mujer_2015_cddffe88/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180290
      sha256: "24180e0942aaba8b2fd2bbeaf4aa0e878422a83c7b0185ad40e4456365e071b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concejal_mujer_2015_cddffe88/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concejal_mujer_2015_cddffe88/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concejal_mujer_2015_cddffe88/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Mujeres Concejalas por Departamento 2015, Bolivia

Información geoespacial del porcentaje de mujeres que son concejalas, siete departamentos tienen alto porcentaje, en relación al año 2010, fue elaborado por el Instituto Nacional de Estadística con información del Tribunal Supremo Electoral.

## Ficha técnica

- **Capa original:** `geonode:concejal_mujer_2015_cddffe88`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_concejal_mujer_2015_cddffe88`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_concejal_mujer_2015_cddffe88)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concejal_mujer_2015_cddffe88/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_concejal_mujer_2015_cddffe88) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_concejal_mujer_2015_cddffe88`).
[^metadata]: Metadatos de geonode:concejal_mujer_2015_cddffe88 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concejal_mujer_2015_cddffe88/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concejal_mujer_2015_cddffe88/datapackage.json`).
