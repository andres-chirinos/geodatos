---
type: "Dataset"
title: "Áreas Prioritarias para Manejo de Castaña y Asaí"
description: "La cobertura representa las áreas de manejo y aprovechamiento de los frutos no maderables (castaña y asaí) que proporcionan los bosques de Pando y el Norte de La Paz."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayacastanayasai_c558e617"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmayacastanayasai_c558e617)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayacastanayasai_c558e617/metadata.json"
    title: "Metadatos de geonode:mmayacastanayasai_c558e617 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayacastanayasai_c558e617/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas Prioritarias para Manejo de Castaña y Asaí"
    alt_label:
      - "geonode:mmayacastanayasai_c558e617"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmayacastanayasai_c558e617"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayacastanayasai_c558e617/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 296678
      sha256: "6c35366b05d38aff884fc7f6060535a507717db8cb515b9b2d46c657c4364da8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayacastanayasai_c558e617/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 566245
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayacastanayasai_c558e617/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49643
      sha256: "8dda68834a91956d366e481a93519007fcf7e3a67ffb62f73b7e2ca4d41d2015"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayacastanayasai_c558e617/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayacastanayasai_c558e617/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayacastanayasai_c558e617/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574407, -15.958419, -62.543334, -9.669631]
---

# Áreas Prioritarias para Manejo de Castaña y Asaí

La cobertura representa las áreas de manejo y aprovechamiento de los frutos no maderables (castaña y asaí) que proporcionan los bosques de Pando y el Norte de La Paz.

## Ficha técnica

- **Capa original:** `geonode:mmayacastanayasai_c558e617`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmayacastanayasai_c558e617`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayacastanayasai_c558e617)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.574407, -15.958419, -62.543334, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayacastanayasai_c558e617/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmayacastanayasai_c558e617) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayacastanayasai_c558e617`).
[^metadata]: Metadatos de geonode:mmayacastanayasai_c558e617 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayacastanayasai_c558e617/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayacastanayasai_c558e617/datapackage.json`).
