---
type: "Dataset"
title: "Proyectos Sudamérica (Puntos) COSIPLAN (2015)"
description: "Puntos que representan la ubicación geográfica de Proyectos de Infraestructura de la Cartera COSIPLAN en los sectores de transporte, energía y comunicaciones. La conformación de esta Cartera fue posible a partir del desarrollo y la aplicación de la Metodología de Planificación Territorial Indicativ…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_f9b52d9d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_f9b52d9d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_f9b52d9d/metadata.json"
    title: "Metadatos de geonode:proyectos_f9b52d9d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_f9b52d9d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Sudamérica (Puntos) COSIPLAN (2015)"
    alt_label:
      - "geonode:proyectos_f9b52d9d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyectos_f9b52d9d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_f9b52d9d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37891
      sha256: "51cdded2f33858ad47e0c65eb5f3db3cae591225d16f657a711e3498cb78bfef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_f9b52d9d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 238909
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_f9b52d9d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43985
      sha256: "c866a0cf8b6c1e451f84a3e58d02a4d67bbcb7e970994f42d8599ecb8c57d775"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_f9b52d9d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_f9b52d9d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_f9b52d9d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.11306, -45.862778, -35.473868, 11.370027]
---

# Proyectos Sudamérica (Puntos) COSIPLAN (2015)

Puntos que representan la ubicación geográfica de Proyectos de Infraestructura de la Cartera COSIPLAN en los sectores de transporte, energía y comunicaciones. La conformación de esta Cartera fue posible a partir del desarrollo y la aplicación de la Metodología de Planificación Territorial Indicativa. Esta Metodología parte de la identificación de Ejes de Integración y Desarrollo (EIDs), los cuales organizan el territorio suramericano y ordenan la Cartera de Proyectos. La aplicación de esta metodología se llevó a cabo a través de las reuniones de los Grupos Técnicos Ejecutivos (GTEs) bajo un esquema de trabajo participativo de los doce países.

## Ficha técnica

- **Capa original:** `geonode:proyectos_f9b52d9d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyectos_f9b52d9d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_f9b52d9d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 316
- **Extensión WGS84:** `[-81.11306, -45.862778, -35.473868, 11.370027]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_f9b52d9d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_f9b52d9d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_f9b52d9d`).
[^metadata]: Metadatos de geonode:proyectos_f9b52d9d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_f9b52d9d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_f9b52d9d/datapackage.json`).
