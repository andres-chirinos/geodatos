---
type: "Dataset"
title: "Plantas de generación eléctrica (2017)"
description: "Distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo. Elaborado por la Autoridad…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2017_2eaa50e7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2017_2eaa50e7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2017_2eaa50e7/metadata.json"
    title: "Metadatos de geonode:planta_generacion_2017_2eaa50e7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2017_2eaa50e7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas de generación eléctrica (2017)"
    alt_label:
      - "geonode:planta_generacion_2017_2eaa50e7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2017_2eaa50e7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2017_2eaa50e7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11554
      sha256: "4e09c404701b54f6fb9d4e880303373c5fc5f03e14942dd422aa377fbfe1950d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2017_2eaa50e7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44318
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2017_2eaa50e7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24224
      sha256: "bc6c732b6eb16e6ae39b971105dc089111d5a0fa7ce4b1c4e9ecb6ecf4095894"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2017_2eaa50e7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2017_2eaa50e7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2017_2eaa50e7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.815806, -22.726243, -58.043194, -10.536779]
---

# Plantas de generación eléctrica (2017)

Distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2017 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:planta_generacion_2017_2eaa50e7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2017_2eaa50e7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2017_2eaa50e7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 103
- **Extensión WGS84:** `[-68.815806, -22.726243, -58.043194, -10.536779]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2017_2eaa50e7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2017_2eaa50e7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2017_2eaa50e7`).
[^metadata]: Metadatos de geonode:planta_generacion_2017_2eaa50e7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2017_2eaa50e7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2017_2eaa50e7/datapackage.json`).
