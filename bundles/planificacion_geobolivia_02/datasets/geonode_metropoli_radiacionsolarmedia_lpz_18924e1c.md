---
type: "Dataset"
title: "Radiación Solar Media de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "La radiación solar es la generatriz de todos los procesos meteorológicos y climáticos que se dan en la superficie terrestre, igualmente el sol es imprescindible para la vida de animales y plantas, en el mapa se observa que el sector Noreste de la Región Metropolitana del Departamento de La Paz pres…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz_18924e1c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz_18924e1c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz_18924e1c/metadata.json"
    title: "Metadatos de geonode:metropoli_radiacionsolarmedia_lpz_18924e1c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz_18924e1c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Radiación Solar Media de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_radiacionsolarmedia_lpz_18924e1c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz_18924e1c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz_18924e1c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 59723
      sha256: "cf8b26f847ba082d3b45f199771418a319830baff4d4685dd36e7639b9d4d1eb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz_18924e1c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 143764
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz_18924e1c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43500
      sha256: "4cd6baedbee98ce4cdaa2526ad94be8c39be1e02e7109d391bae21f0f61de798"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz_18924e1c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz_18924e1c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz_18924e1c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Radiación Solar Media de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)

La radiación solar es la generatriz de todos los procesos meteorológicos y climáticos que se dan en la superficie terrestre, igualmente el sol es imprescindible para la vida de animales y plantas, en el mapa se observa que el sector Noreste de la Región Metropolitana del Departamento de La Paz presenta los valores más bajos de radiación, entre los 4.5 hasta 5.4 Kwh/m2-dia debido a que el territorio está ubicado en una zona de baja altitud sobre el nivel del mar. En el sector Suroeste la radiación solar aumenta al encontrarse el altiplano con un clima seco y una altitud mayor con respecto al nivel del mar, presenta valores de 5.4 hasta 6.3 Kwh/m2-dia. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_radiacionsolarmedia_lpz_18924e1c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz_18924e1c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz_18924e1c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz_18924e1c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz_18924e1c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz_18924e1c`).
[^metadata]: Metadatos de geonode:metropoli_radiacionsolarmedia_lpz_18924e1c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz_18924e1c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz_18924e1c/datapackage.json`).
