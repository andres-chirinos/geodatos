---
type: "Dataset"
title: "Fallas geológicas de Bolivia (2000)"
description: "Información geoespacial de la discontinuidad que se forma por fractura en las rocas de la corteza terrestre (fallas), a lo largo de la cual ha habido movimiento de uno de los lados respecto del otro, identificando fallas en territorio boliviano de hasta miles de kilómetros de longitud principalment…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fallas_8dd368f7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_fallas_8dd368f7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fallas_8dd368f7/metadata.json"
    title: "Metadatos de geonode:fallas_8dd368f7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fallas_8dd368f7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fallas geológicas de Bolivia (2000)"
    alt_label:
      - "geonode:fallas_8dd368f7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_fallas_8dd368f7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fallas_8dd368f7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 911267
      sha256: "5f79b3c0ad8870185539d22ede4f8aa0bef179a0641db88343878e3c3ba311d2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fallas_8dd368f7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2392396
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fallas_8dd368f7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 302794
      sha256: "0744c27b972207c9f60d2ad694eb8b7e8c3af1734a919861c10acba8c7ec9801"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fallas_8dd368f7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fallas_8dd368f7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fallas_8dd368f7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.497983, -22.885401, -57.76888, -13.508393]
---

# Fallas geológicas de Bolivia (2000)

Información geoespacial de la discontinuidad que se forma por fractura en las rocas de la corteza terrestre (fallas), a lo largo de la cual ha habido movimiento de uno de los lados respecto del otro, identificando fallas en territorio boliviano de hasta miles de kilómetros de longitud principalmente en la Faja Subandina, Cordillera Oriental Altiplano y la cordillera Occidental. Elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en el año 2000 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:fallas_8dd368f7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_fallas_8dd368f7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fallas_8dd368f7)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3748
- **Extensión WGS84:** `[-69.497983, -22.885401, -57.76888, -13.508393]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fallas_8dd368f7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_fallas_8dd368f7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fallas_8dd368f7`).
[^metadata]: Metadatos de geonode:fallas_8dd368f7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fallas_8dd368f7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fallas_8dd368f7/datapackage.json`).
