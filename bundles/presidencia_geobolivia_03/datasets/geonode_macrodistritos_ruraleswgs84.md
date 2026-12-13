---
type: "Dataset"
title: "Mapa de Macrodistritos Rurales del Municipio de La Paz"
description: "Los distritos municipales son espacios desconcentrados de administración, gestión, planificación, participación ciudadana y descentralización de servicios (Ley Nº 031 Marco de Autonomías y Descentralización “Andrés Ibáñez” Municipio de La Paz actualmente cuenta con 2 distritos rurales, Zongo y Hamp…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_macrodistritos_ruraleswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_macrodistritos_ruraleswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistritos_ruraleswgs84/metadata.json"
    title: "Metadatos de geonode:macrodistritos_ruraleswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistritos_ruraleswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Macrodistritos Rurales del Municipio de La Paz"
    alt_label:
      - "geonode:macrodistritos_ruraleswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_macrodistritos_ruraleswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_macrodistritos_ruraleswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 71466
      sha256: "2032647c32d4eb44dcd4b78d6913aa7f54f014911183990270b2495bff281163"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_macrodistritos_ruraleswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 133505
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_macrodistritos_ruraleswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41057
      sha256: "da231c38c36a76d390cd24aa3b0ee5af0dc0a9e6969f53a0b4cbeb4aa250e8de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistritos_ruraleswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistritos_ruraleswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistritos_ruraleswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.542821, -67.623581, -15.496617]
---

# Mapa de Macrodistritos Rurales del Municipio de La Paz

Los distritos municipales son espacios desconcentrados de administración, gestión, planificación, participación ciudadana y descentralización de servicios (Ley Nº 031 Marco de Autonomías y Descentralización “Andrés Ibáñez” Municipio de La Paz actualmente cuenta con 2 distritos rurales, Zongo y Hampaturi. Ambos distritos cuentan con características fisiográficas, ecológicas y sociales diferenciadas, abarcando paisajes desde los cordilleranos, valles, hasta trópico.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:macrodistritos_ruraleswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_macrodistritos_ruraleswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_macrodistritos_ruraleswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.261256, -16.542821, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistritos_ruraleswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_macrodistritos_ruraleswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_macrodistritos_ruraleswgs84`).
[^metadata]: Metadatos de geonode:macrodistritos_ruraleswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistritos_ruraleswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistritos_ruraleswgs84/datapackage.json`).
