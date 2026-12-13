---
type: "Dataset"
title: "Temperatura media anual Bolivia (2002)"
description: "Información geoespacial de los ocho rangos de temperaturas medias anuales que van desde mayor a 25°C, y menor a 7°C, asignados por el estudio del Balance Hídrico y el estudio de Cuencas Hidrográficas de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_temperaturac_c7cb21c4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_temperaturac_c7cb21c4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_temperaturac_c7cb21c4/metadata.json"
    title: "Metadatos de geonode:temperaturac_c7cb21c4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_temperaturac_c7cb21c4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Temperatura media anual Bolivia (2002)"
    alt_label:
      - "geonode:temperaturac_c7cb21c4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_temperaturac_c7cb21c4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_temperaturac_c7cb21c4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 218796
      sha256: "851742c2b07d2ee78ae00f79c51d542280a72d2de4b632c0d15c736334f0a784"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_temperaturac_c7cb21c4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 511836
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_temperaturac_c7cb21c4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88441
      sha256: "55133b98164e1e5cb1e8888d4180dd4658d49638119791a8fa42a4ac6ac6336d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_temperaturac_c7cb21c4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_temperaturac_c7cb21c4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_temperaturac_c7cb21c4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.453541, -9.654608]
---

# Temperatura media anual Bolivia (2002)

Información geoespacial de los ocho rangos de temperaturas medias anuales que van desde mayor a 25°C, y menor a 7°C, asignados por el estudio del Balance Hídrico y el estudio de Cuencas Hidrográficas de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:temperaturac_c7cb21c4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_temperaturac_c7cb21c4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_temperaturac_c7cb21c4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.453541, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_temperaturac_c7cb21c4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_temperaturac_c7cb21c4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_temperaturac_c7cb21c4`).
[^metadata]: Metadatos de geonode:temperaturac_c7cb21c4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_temperaturac_c7cb21c4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_temperaturac_c7cb21c4/datapackage.json`).
