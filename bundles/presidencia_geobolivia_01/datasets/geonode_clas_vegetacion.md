---
type: "Dataset"
title: "Mapa de clasificación de la vegetación del departamento de Chuquisaca_ 2000"
description: "Este mapa temático muestra los diferentes tipos de vegetación existentes en el departamento de Chuquisaca. El mapa trata de organizar la información de variables de vegetación (inventarios florísticos y estructurales) para establecer la clasificación de la aptitud de la tierra, obtenidas mediante u…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clas_vegetacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clas_vegetacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_vegetacion/metadata.json"
    title: "Metadatos de geonode:clas_vegetacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_vegetacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de clasificación de la vegetación del departamento de Chuquisaca_ 2000"
    alt_label:
      - "geonode:clas_vegetacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_clas_vegetacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clas_vegetacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 946523
      sha256: "c5d9a75ac79d8fa8f610a14d8350698bd4122d3cdce5b622775f23b2c963a39a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clas_vegetacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2982160
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clas_vegetacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 472059
      sha256: "ef1d653842f60b956cf0ba7fb0d9d9bc7a00eaadeda86faa61ba4418e4fa9ee2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_vegetacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_vegetacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_vegetacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.69335, -21.512375, -62.196047, -18.344584]
---

# Mapa de clasificación de la vegetación del departamento de Chuquisaca_ 2000

Este mapa temático muestra los diferentes tipos de vegetación existentes en el departamento de Chuquisaca. El mapa trata de organizar la información de variables de vegetación (inventarios florísticos y estructurales) para establecer la clasificación de la aptitud de la tierra, obtenidas mediante un trabajo de campo e información secundaria, identificándose así unidades homogéneas. Elaborado por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia (ZONISIG) de la Unidad de Ordenamiento Territorial, en el año 2000 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:clas_vegetacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_clas_vegetacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clas_vegetacion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 409
- **Extensión WGS84:** `[-65.69335, -21.512375, -62.196047, -18.344584]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_vegetacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clas_vegetacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clas_vegetacion`).
[^metadata]: Metadatos de geonode:clas_vegetacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_vegetacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_vegetacion/datapackage.json`).
