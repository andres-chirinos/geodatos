---
type: "Dataset"
title: "Capitales municipales de Bolivia"
description: "Información geoespacial sobre las capitales de los municipios de cada departamento de Bolivia, que nos muestra los centros administrativos de cada municipio del país. realizado por el Instituto Nacional de Estadística INE, y publicado por la Universidad de Texas."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capitalesmunicipales_b3ce064d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_capitalesmunicipales_b3ce064d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitalesmunicipales_b3ce064d/metadata.json"
    title: "Metadatos de geonode:capitalesmunicipales_b3ce064d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitalesmunicipales_b3ce064d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Capitales municipales de Bolivia"
    alt_label:
      - "geonode:capitalesmunicipales_b3ce064d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_capitalesmunicipales_b3ce064d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capitalesmunicipales_b3ce064d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34170
      sha256: "bfa25a88233ca6a5f5c0987c2ea0008477136a906c0b255e911fb35586a0923f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capitalesmunicipales_b3ce064d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 175479
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capitalesmunicipales_b3ce064d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61801
      sha256: "4eb7df5ed505a13660acf43b1f53a8404e91f27de091ed049699c95d2cdc01f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitalesmunicipales_b3ce064d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitalesmunicipales_b3ce064d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitalesmunicipales_b3ce064d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567313, -22.733069, -57.716281, -10.0592]
---

# Capitales municipales de Bolivia

Información geoespacial sobre las capitales de los municipios de cada departamento de Bolivia, que nos muestra los centros administrativos de cada municipio del país. realizado por el Instituto Nacional de Estadística INE, y publicado por la Universidad de Texas.

## Ficha técnica

- **Capa original:** `geonode:capitalesmunicipales_b3ce064d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_capitalesmunicipales_b3ce064d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capitalesmunicipales_b3ce064d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 329
- **Extensión WGS84:** `[-69.567313, -22.733069, -57.716281, -10.0592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitalesmunicipales_b3ce064d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_capitalesmunicipales_b3ce064d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capitalesmunicipales_b3ce064d`).
[^metadata]: Metadatos de geonode:capitalesmunicipales_b3ce064d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitalesmunicipales_b3ce064d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitalesmunicipales_b3ce064d/datapackage.json`).
