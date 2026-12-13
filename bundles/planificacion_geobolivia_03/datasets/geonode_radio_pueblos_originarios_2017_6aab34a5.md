---
type: "Dataset"
title: "Distribución de Radios de los Pueblos Originarios (RPO's) (2017)"
description: "Información geoespacial de la distribución de Radios de los Pueblos Originarios, también conocidas como RPO's, componente de la Red Nacional de los Pueblos Indígenas y Originarios a nivel nacional, que corresponden a localidades en las que se registra la implementación de una radio de carácter soci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_radio_pueblos_originarios_2017_6aab34a5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_radio_pueblos_originarios_2017_6aab34a5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_radio_pueblos_originarios_2017_6aab34a5/metadata.json"
    title: "Metadatos de geonode:radio_pueblos_originarios_2017_6aab34a5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_radio_pueblos_originarios_2017_6aab34a5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distribución de Radios de los Pueblos Originarios (RPO's) (2017)"
    alt_label:
      - "geonode:radio_pueblos_originarios_2017_6aab34a5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_radio_pueblos_originarios_2017_6aab34a5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_radio_pueblos_originarios_2017_6aab34a5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11264
      sha256: "3e8a3c117a83ad65ef41c705a7c6bf1b4630273b42f9e4a1848785ab4d2f9ad3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_radio_pueblos_originarios_2017_6aab34a5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36033
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_radio_pueblos_originarios_2017_6aab34a5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26849
      sha256: "523fcf1716fac7d55a14d82aee36b86b5cfbd13047a1d18374ab0b6fc3817b60"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_radio_pueblos_originarios_2017_6aab34a5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_radio_pueblos_originarios_2017_6aab34a5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_radio_pueblos_originarios_2017_6aab34a5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.566223, -22.733028, -57.805088, -10.52193]
---

# Distribución de Radios de los Pueblos Originarios (RPO's) (2017)

Información geoespacial de la distribución de Radios de los Pueblos Originarios, también conocidas como RPO's, componente de la Red Nacional de los Pueblos Indígenas y Originarios a nivel nacional, que corresponden a localidades en las que se registra la implementación de una radio de carácter social o comunitaria. Elaborado por GeoBolivia en base a datos de 96 RPO's proporcionadas por el Ministerio de Comunicación en agosto de 2017.

## Ficha técnica

- **Capa original:** `geonode:radio_pueblos_originarios_2017_6aab34a5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_radio_pueblos_originarios_2017_6aab34a5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_radio_pueblos_originarios_2017_6aab34a5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 96
- **Extensión WGS84:** `[-69.566223, -22.733028, -57.805088, -10.52193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_radio_pueblos_originarios_2017_6aab34a5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_radio_pueblos_originarios_2017_6aab34a5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_radio_pueblos_originarios_2017_6aab34a5`).
[^metadata]: Metadatos de geonode:radio_pueblos_originarios_2017_6aab34a5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_radio_pueblos_originarios_2017_6aab34a5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_radio_pueblos_originarios_2017_6aab34a5/datapackage.json`).
