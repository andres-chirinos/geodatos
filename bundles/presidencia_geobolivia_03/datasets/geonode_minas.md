---
type: "Dataset"
title: "Mapa de actividad minera en Bolivia_ 2002"
description: "Este mapa representa la actividad minera en el país siendo un potencial riesgo para la población y el medio ambiente se localizan predominantemente en los departamentos de Potosi, Oruro y La Paz a lo largo de la cordillera Oriental, Occidental y el Altiplano La actividad y presencia antropica es al…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_minas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_minas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_minas/metadata.json"
    title: "Metadatos de geonode:minas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_minas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de actividad minera en Bolivia_ 2002"
    alt_label:
      - "geonode:minas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_minas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_minas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 71576
      sha256: "8ddd5805ff48f10d52902522beef0a08a03207e3de228b2ce263ac6a6bbadf3e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_minas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 648153
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_minas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76560
      sha256: "bec87a588d2691ad42cfb932c004fb3c9b538be0d7c284cdea79460070729ec8"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_minas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_minas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_minas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.535037, -22.803274, -57.834749, -9.696068]
---

# Mapa de actividad minera en Bolivia_ 2002

Este mapa representa la actividad minera en el país siendo un potencial riesgo para la población y el medio ambiente se localizan predominantemente en los departamentos de Potosi, Oruro y La Paz a lo largo de la cordillera Oriental, Occidental y el Altiplano La actividad y presencia antropica es alta y los gradosde vulnerabilidad variaran de acuerdo al grado de desarrollo alcanzado por las poblaciones. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:minas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_minas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_minas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 874
- **Extensión WGS84:** `[-69.535037, -22.803274, -57.834749, -9.696068]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_minas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_minas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_minas`).
[^metadata]: Metadatos de geonode:minas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_minas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_minas/datapackage.json`).
