---
type: "Dataset"
title: "Hidrografía de la Región Metropolitana del Departamento de La Paz (2017)"
description: "Información geoespacial de la red hidrográfica de la Región Metropolitana del Departamento de La Paz. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Munici…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_hidrografia_lpz_f0c1b6b7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_hidrografia_lpz_f0c1b6b7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_hidrografia_lpz_f0c1b6b7/metadata.json"
    title: "Metadatos de geonode:metropoli_hidrografia_lpz_f0c1b6b7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_hidrografia_lpz_f0c1b6b7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hidrografía de la Región Metropolitana del Departamento de La Paz (2017)"
    alt_label:
      - "geonode:metropoli_hidrografia_lpz_f0c1b6b7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_hidrografia_lpz_f0c1b6b7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_hidrografia_lpz_f0c1b6b7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 445189
      sha256: "90a605a611739b4d02c9281c587435b10743c468b5136dba8399dc4d27ef0994"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_hidrografia_lpz_f0c1b6b7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1254272
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_hidrografia_lpz_f0c1b6b7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 234115
      sha256: "72ca372bd6cbbe7ec60aa775cc477e04983dce9722a565714421f2bd23697850"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_hidrografia_lpz_f0c1b6b7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_hidrografia_lpz_f0c1b6b7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_hidrografia_lpz_f0c1b6b7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041704, -17.266636, -66.876854, -15.285321]
---

# Hidrografía de la Región Metropolitana del Departamento de La Paz (2017)

Información geoespacial de la red hidrográfica de la Región Metropolitana del Departamento de La Paz. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_hidrografia_lpz_f0c1b6b7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_hidrografia_lpz_f0c1b6b7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_hidrografia_lpz_f0c1b6b7)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1812
- **Extensión WGS84:** `[-69.041704, -17.266636, -66.876854, -15.285321]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_hidrografia_lpz_f0c1b6b7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_hidrografia_lpz_f0c1b6b7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_hidrografia_lpz_f0c1b6b7`).
[^metadata]: Metadatos de geonode:metropoli_hidrografia_lpz_f0c1b6b7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_hidrografia_lpz_f0c1b6b7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_hidrografia_lpz_f0c1b6b7/datapackage.json`).
