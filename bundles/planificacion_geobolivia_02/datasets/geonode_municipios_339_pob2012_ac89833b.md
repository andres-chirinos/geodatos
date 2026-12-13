---
type: "Dataset"
title: "Población por Municipios Según Censo (2012)"
description: "Información geoespacial de población por ,municipio en base a los datos resultantes del Censo 2012, relizado por el Instituto Nacional de Estadística (INE). Elaborado por el Área de Cartografía del Instituto de Estadística Nacional (INE),en año 2012."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_339_pob2012_ac89833b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_339_pob2012_ac89833b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_339_pob2012_ac89833b/metadata.json"
    title: "Metadatos de geonode:municipios_339_pob2012_ac89833b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_339_pob2012_ac89833b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población por Municipios Según Censo (2012)"
    alt_label:
      - "geonode:municipios_339_pob2012_ac89833b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_339_pob2012_ac89833b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_339_pob2012_ac89833b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8091212
      sha256: "fa1dac736737517731dc580908d8829039679fb90c7181b3e8c03c29df879fbb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_339_pob2012_ac89833b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27153168
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_339_pob2012_ac89833b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1890399
      sha256: "17cef5148b6d5ea878b865d36ac1ddef6f5fc51193fbf660ed3abcbfc137741d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_339_pob2012_ac89833b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_339_pob2012_ac89833b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_339_pob2012_ac89833b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Población por Municipios Según Censo (2012)

Información geoespacial de población por ,municipio en base a los datos resultantes del Censo 2012, relizado por el Instituto Nacional de Estadística (INE). Elaborado por el Área de Cartografía del Instituto de Estadística Nacional (INE),en año 2012.

## Ficha técnica

- **Capa original:** `geonode:municipios_339_pob2012_ac89833b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_339_pob2012_ac89833b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_339_pob2012_ac89833b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_339_pob2012_ac89833b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_339_pob2012_ac89833b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_339_pob2012_ac89833b`).
[^metadata]: Metadatos de geonode:municipios_339_pob2012_ac89833b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_339_pob2012_ac89833b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_339_pob2012_ac89833b/datapackage.json`).
