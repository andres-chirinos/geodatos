---
type: "Dataset"
title: "Área Urbana y Rural Municipio El Alto (2015)"
description: "Información geoespacial de la clasificación del espacio geográfico, diferenciando dos áreas Urbana y Rural del Municipio de El Alto, la primera se caracteriza por contar con mayor número de población en relación a la segunda. Información obtenida del Altas Geográfico del Municipio de El Alto presen…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_urbano_rural_685aac13"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_urbano_rural_685aac13)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_urbano_rural_685aac13/metadata.json"
    title: "Metadatos de geonode:elalto_urbano_rural_685aac13 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_urbano_rural_685aac13/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Urbana y Rural Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_urbano_rural_685aac13"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_urbano_rural_685aac13"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_urbano_rural_685aac13/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9682
      sha256: "ad70c757576f38be82c6457372d0f009c4cd095a4b2a4edad2a367d067ff78bb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_urbano_rural_685aac13/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19460
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_urbano_rural_685aac13/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27450
      sha256: "2a8189183508d2606c04bf872bc9b2bb3b5e432c9e7ed18fc5a4df790fb8b4a3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_urbano_rural_685aac13/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_urbano_rural_685aac13/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_urbano_rural_685aac13/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.320132, -16.666984, -68.108265, -16.262656]
---

# Área Urbana y Rural Municipio El Alto (2015)

Información geoespacial de la clasificación del espacio geográfico, diferenciando dos áreas Urbana y Rural del Municipio de El Alto, la primera se caracteriza por contar con mayor número de población en relación a la segunda. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_urbano_rural_685aac13`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_urbano_rural_685aac13`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_urbano_rural_685aac13)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.320132, -16.666984, -68.108265, -16.262656]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_urbano_rural_685aac13/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_urbano_rural_685aac13) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_urbano_rural_685aac13`).
[^metadata]: Metadatos de geonode:elalto_urbano_rural_685aac13 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_urbano_rural_685aac13/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_urbano_rural_685aac13/datapackage.json`).
