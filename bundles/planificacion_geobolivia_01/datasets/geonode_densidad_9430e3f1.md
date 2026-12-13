---
type: "Dataset"
title: "Densidad de población permanente en la cuenca del altiplano del departamento de La Paz (1998)"
description: "Información geoespacial que muestra la relación existente entre el número de habitantes de una región administrativa por kilómetro cuadrado, en cuatro clases poblacionales. Producido por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_9430e3f1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_9430e3f1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_9430e3f1/metadata.json"
    title: "Metadatos de geonode:densidad_9430e3f1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_9430e3f1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Densidad de población permanente en la cuenca del altiplano del departamento de La Paz (1998)"
    alt_label:
      - "geonode:densidad_9430e3f1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_densidad_9430e3f1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_9430e3f1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 96407
      sha256: "d3e118b48d5ea208a1ab8b51a2dd182c343d7f5bd16d477e17ff076befa5f4a1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_9430e3f1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 294651
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_9430e3f1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 93614
      sha256: "d0c9a21b04f5a47b89ff3058483a6beef122077ec4a2b5c1b00046c0ef15dafe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_9430e3f1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_9430e3f1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_9430e3f1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643946, -18.059989, -67.461332, -14.655476]
---

# Densidad de población permanente en la cuenca del altiplano del departamento de La Paz (1998)

Información geoespacial que muestra la relación existente entre el número de habitantes de una región administrativa por kilómetro cuadrado, en cuatro clases poblacionales. Producido por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia - ZONISIG en el año 1998

## Ficha técnica

- **Capa original:** `geonode:densidad_9430e3f1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_densidad_9430e3f1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_9430e3f1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-69.643946, -18.059989, -67.461332, -14.655476]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_9430e3f1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_9430e3f1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_9430e3f1`).
[^metadata]: Metadatos de geonode:densidad_9430e3f1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_9430e3f1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_9430e3f1/datapackage.json`).
