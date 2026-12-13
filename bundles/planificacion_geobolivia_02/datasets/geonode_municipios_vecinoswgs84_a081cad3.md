---
type: "Dataset"
title: "Municipios Vecinos al Municipio de La Paz (2013)"
description: "Información geoespacial de los limites que tiene El Municipio de La Paz con los Municipios vecinos. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_vecinoswgs84_a081cad3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_vecinoswgs84_a081cad3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_vecinoswgs84_a081cad3/metadata.json"
    title: "Metadatos de geonode:municipios_vecinoswgs84_a081cad3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_vecinoswgs84_a081cad3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Vecinos al Municipio de La Paz (2013)"
    alt_label:
      - "geonode:municipios_vecinoswgs84_a081cad3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_vecinoswgs84_a081cad3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_vecinoswgs84_a081cad3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23493
      sha256: "805d774ece3a6157474d89e1a159d71a6683834a17a53be26d8085e7719d87d2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_vecinoswgs84_a081cad3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47268
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_vecinoswgs84_a081cad3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42408
      sha256: "e828888d4185afb874f65463a6c5105e38d204209c28bc12a8ba95cdd93dbd50"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_vecinoswgs84_a081cad3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_vecinoswgs84_a081cad3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_vecinoswgs84_a081cad3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.609666, -16.906708, -67.132272, -15.098211]
---

# Municipios Vecinos al Municipio de La Paz (2013)

Información geoespacial de los limites que tiene El Municipio de La Paz con los Municipios vecinos. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:municipios_vecinoswgs84_a081cad3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_vecinoswgs84_a081cad3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_vecinoswgs84_a081cad3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-68.609666, -16.906708, -67.132272, -15.098211]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_vecinoswgs84_a081cad3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_vecinoswgs84_a081cad3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_vecinoswgs84_a081cad3`).
[^metadata]: Metadatos de geonode:municipios_vecinoswgs84_a081cad3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_vecinoswgs84_a081cad3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_vecinoswgs84_a081cad3/datapackage.json`).
