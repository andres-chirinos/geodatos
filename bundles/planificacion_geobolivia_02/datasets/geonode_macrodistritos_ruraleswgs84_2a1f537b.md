---
type: "Dataset"
title: "Macrodistritos Rurales del Municipio de La Paz (2013)"
description: "Los distritos municipales son espacios desconcentrados de administración, gestión, planificación, participación ciudadana y descentralización de servicios (Ley Nº 031 Marco de Autonomías y Descentralización “Andrés Ibáñez” Municipio de La Paz actualmente cuenta con 2 distritos rurales, Zongo y Hamp…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_macrodistritos_ruraleswgs84_2a1f537b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_macrodistritos_ruraleswgs84_2a1f537b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistritos_ruraleswgs84_2a1f537b/metadata.json"
    title: "Metadatos de geonode:macrodistritos_ruraleswgs84_2a1f537b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistritos_ruraleswgs84_2a1f537b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Macrodistritos Rurales del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:macrodistritos_ruraleswgs84_2a1f537b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_macrodistritos_ruraleswgs84_2a1f537b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_macrodistritos_ruraleswgs84_2a1f537b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54348
      sha256: "45399bd12e619bfb6e71cc18d5660a574261de419780a711a42e2b31efed15c8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_macrodistritos_ruraleswgs84_2a1f537b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 133531
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_macrodistritos_ruraleswgs84_2a1f537b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41057
      sha256: "da231c38c36a76d390cd24aa3b0ee5af0dc0a9e6969f53a0b4cbeb4aa250e8de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistritos_ruraleswgs84_2a1f537b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistritos_ruraleswgs84_2a1f537b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistritos_ruraleswgs84_2a1f537b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.542821, -67.623581, -15.496617]
---

# Macrodistritos Rurales del Municipio de La Paz (2013)

Los distritos municipales son espacios desconcentrados de administración, gestión, planificación, participación ciudadana y descentralización de servicios (Ley Nº 031 Marco de Autonomías y Descentralización “Andrés Ibáñez” Municipio de La Paz actualmente cuenta con 2 distritos rurales, Zongo y Hampaturi. Ambos distritos cuentan con características fisiográficas, ecológicas y sociales diferenciadas, abarcando paisajes desde los cordilleranos, valles, hasta trópico. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:macrodistritos_ruraleswgs84_2a1f537b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_macrodistritos_ruraleswgs84_2a1f537b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_macrodistritos_ruraleswgs84_2a1f537b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.261256, -16.542821, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistritos_ruraleswgs84_2a1f537b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_macrodistritos_ruraleswgs84_2a1f537b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_macrodistritos_ruraleswgs84_2a1f537b`).
[^metadata]: Metadatos de geonode:macrodistritos_ruraleswgs84_2a1f537b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistritos_ruraleswgs84_2a1f537b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistritos_ruraleswgs84_2a1f537b/datapackage.json`).
