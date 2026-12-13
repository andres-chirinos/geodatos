---
type: "Dataset"
title: "Fisiográfico Región Metropolitana de La Paz (2017)"
description: "La Región Metropolitana del departamento de La Paz se encuentra ubicado entre dos grandes unidades fisiográficas, las cuales son: Cordillera y Altiplano con una distribución de 68% y 30% respectivamente, al mismo tiempo estas dos grandes unidades se subdividen en otras categorías más especificas co…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_fisiografia_lpz_c248643d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_fisiografia_lpz_c248643d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_fisiografia_lpz_c248643d/metadata.json"
    title: "Metadatos de geonode:metropoli_fisiografia_lpz_c248643d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_fisiografia_lpz_c248643d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fisiográfico Región Metropolitana de La Paz (2017)"
    alt_label:
      - "geonode:metropoli_fisiografia_lpz_c248643d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_fisiografia_lpz_c248643d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_fisiografia_lpz_c248643d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 99936
      sha256: "4403edac0a99d04f694305ad676899f55a3317e59c1051bf7944efdb6e3ccac5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_fisiografia_lpz_c248643d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 293182
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_fisiografia_lpz_c248643d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81568
      sha256: "7cb80f8d8ee50798c660a4a35b64069c5d09b96be4c46d30308be26d09dd36fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_fisiografia_lpz_c248643d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_fisiografia_lpz_c248643d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_fisiografia_lpz_c248643d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Fisiográfico Región Metropolitana de La Paz (2017)

La Región Metropolitana del departamento de La Paz se encuentra ubicado entre dos grandes unidades fisiográficas, las cuales son: Cordillera y Altiplano con una distribución de 68% y 30% respectivamente, al mismo tiempo estas dos grandes unidades se subdividen en otras categorías más especificas como ser: Colinas, Serranías, Llanuras, Montañas, Morrenas, Piedemontes y Valles. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_fisiografia_lpz_c248643d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_fisiografia_lpz_c248643d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_fisiografia_lpz_c248643d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_fisiografia_lpz_c248643d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_fisiografia_lpz_c248643d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_fisiografia_lpz_c248643d`).
[^metadata]: Metadatos de geonode:metropoli_fisiografia_lpz_c248643d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_fisiografia_lpz_c248643d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_fisiografia_lpz_c248643d/datapackage.json`).
