---
type: "Dataset"
title: "Sistemas de Riego Cofinanciadas por el FONADIN, Bolivia (2018)"
description: "Información geoespacial de los 47 proyectos de sistemas de riego cofinanciados por FONADIN, en el territorio nacional, estos proyectos son la construcción de: Batería de atajados, Canalización de Riego, Sistemas de Microriego y Riego. Información obtenida del Fondo Nacional de Desarrollo Integral (…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_de_riego_5644d91f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sistemas_de_riego_5644d91f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_de_riego_5644d91f/metadata.json"
    title: "Metadatos de geonode:sistemas_de_riego_5644d91f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_de_riego_5644d91f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistemas de Riego Cofinanciadas por el FONADIN, Bolivia (2018)"
    alt_label:
      - "geonode:sistemas_de_riego_5644d91f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_sistemas_de_riego_5644d91f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_de_riego_5644d91f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10335
      sha256: "23044f273f5c3ed20463bb2ecd72baab0325c70267396f555d33a46c63695ff8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_de_riego_5644d91f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28502
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_de_riego_5644d91f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32929
      sha256: "8cd79779e6b18f168dcf974a5b5d078298de85daa958576776bc87f681673c1e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_de_riego_5644d91f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_de_riego_5644d91f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_de_riego_5644d91f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.83449, -18.860643, -65.186673, -16.801946]
---

# Sistemas de Riego Cofinanciadas por el FONADIN, Bolivia (2018)

Información geoespacial de los 47 proyectos de sistemas de riego cofinanciados por FONADIN, en el territorio nacional, estos proyectos son la construcción de: Batería de atajados, Canalización de Riego, Sistemas de Microriego y Riego. Información obtenida del Fondo Nacional de Desarrollo Integral (FONADIN), dato publicado el 9 de mayo 2018.

## Ficha técnica

- **Capa original:** `geonode:sistemas_de_riego_5644d91f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_sistemas_de_riego_5644d91f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_de_riego_5644d91f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-66.83449, -18.860643, -65.186673, -16.801946]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_de_riego_5644d91f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sistemas_de_riego_5644d91f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_de_riego_5644d91f`).
[^metadata]: Metadatos de geonode:sistemas_de_riego_5644d91f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_de_riego_5644d91f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_de_riego_5644d91f/datapackage.json`).
