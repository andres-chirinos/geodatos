---
type: "Dataset"
title: "Empresas Recicladoras en las ciudades de La Paz y El Alto (2011)"
description: "Información geoespacial de la distribución espacial de las principales empresas de reciclaje. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD),…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_empresas_recicladoras_lpea_e8b20300"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_empresas_recicladoras_lpea_e8b20300)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_empresas_recicladoras_lpea_e8b20300/metadata.json"
    title: "Metadatos de geonode:empresas_recicladoras_lpea_e8b20300 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_empresas_recicladoras_lpea_e8b20300/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Empresas Recicladoras en las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:empresas_recicladoras_lpea_e8b20300"
      - "geodatosbolivia_planificacion_geobolivia_geonode_empresas_recicladoras_lpea_e8b20300"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_empresas_recicladoras_lpea_e8b20300/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5148
      sha256: "90dfb34eb8070aab5be2374e1018220cacdd47a35500865437b011747af85711"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_empresas_recicladoras_lpea_e8b20300/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8244
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_empresas_recicladoras_lpea_e8b20300/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20309
      sha256: "8dc8b77f8c91aae555226721087abbd5132806ee1272e0b58d2696db60684414"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_empresas_recicladoras_lpea_e8b20300/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_empresas_recicladoras_lpea_e8b20300/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_empresas_recicladoras_lpea_e8b20300/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.227213, -16.578014, -68.115559, -16.463956]
---

# Empresas Recicladoras en las ciudades de La Paz y El Alto (2011)

Información geoespacial de la distribución espacial de las principales empresas de reciclaje. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:empresas_recicladoras_lpea_e8b20300`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_empresas_recicladoras_lpea_e8b20300`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_empresas_recicladoras_lpea_e8b20300)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-68.227213, -16.578014, -68.115559, -16.463956]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_empresas_recicladoras_lpea_e8b20300/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_empresas_recicladoras_lpea_e8b20300) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_empresas_recicladoras_lpea_e8b20300`).
[^metadata]: Metadatos de geonode:empresas_recicladoras_lpea_e8b20300 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_empresas_recicladoras_lpea_e8b20300/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_empresas_recicladoras_lpea_e8b20300/datapackage.json`).
