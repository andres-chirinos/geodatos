---
type: "Dataset"
title: "Mapa de vegetación de la cuenca del altiplano del departamento de La Paz_ 1998"
description: "Este mapa temático muestra los diferentes tipos de vegetación existentes en la región de la cuenca del altiplano del Departamento de La Paz. El mapa trata de organizar la información de variables de vegetación (inventarios florísticos y estructurales) para establecer la clasificación de la aptitud…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_veget"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_veget)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_veget/metadata.json"
    title: "Metadatos de geonode:veget en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_veget/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de vegetación de la cuenca del altiplano del departamento de La Paz_ 1998"
    alt_label:
      - "geonode:veget"
      - "geodatosbolivia_presidencia_geobolivia_geonode_veget"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_veget/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 464711
      sha256: "d2f55610b3fcc812500b06c3b2f63da8ebcda48f8cc86f0977ac8884ea6e1e91"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_veget/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1558091
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_veget/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 298193
      sha256: "40b4e31f4f4ef7ed52300c18148a31bf5403f0d05b4b2f0ab9260be993a9be7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_veget/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_veget/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_veget/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643982, -18.059971, -67.46138, -14.655476]
---

# Mapa de vegetación de la cuenca del altiplano del departamento de La Paz_ 1998

Este mapa temático muestra los diferentes tipos de vegetación existentes en la región de la cuenca del altiplano del Departamento de La Paz. El mapa trata de organizar la información de variables de vegetación (inventarios florísticos y estructurales) para establecer la clasificación de la aptitud de la tierra, obtenidas mediante un trabajo de campo e información secundaria, identificándose así unidades homogéneas mediante la interpretación de imágenes de satelite LANDSAT TM a escala 1:250.000. Producido por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia - ZONISIG, en el año 2002.

## Ficha técnica

- **Capa original:** `geonode:veget`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_veget`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_veget)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 415
- **Extensión WGS84:** `[-69.643982, -18.059971, -67.46138, -14.655476]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_veget/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_veget) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_veget`).
[^metadata]: Metadatos de geonode:veget en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_veget/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_veget/datapackage.json`).
