---
type: "Dataset"
title: "Área Natural de Manejo Integrado Municipal Serranía San Lorenzo - GAM San Javier"
description: "Información geográfica del Área Natural de Manejo Integrado Municipal Serranía San Lorenzo, creada mediante Ley Autonómica Municipal de Nº 197/2021 de fecha 16 de marzo de 2021. Tiene el propósito de conservar los bosques y la biodiversidad, considerados de vital importancia para asegurar las áreas…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayasanlorenzo_2e8719d6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmayasanlorenzo_2e8719d6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayasanlorenzo_2e8719d6/metadata.json"
    title: "Metadatos de geonode:mmayasanlorenzo_2e8719d6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayasanlorenzo_2e8719d6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado Municipal Serranía San Lorenzo - GAM San Javier"
    alt_label:
      - "geonode:mmayasanlorenzo_2e8719d6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmayasanlorenzo_2e8719d6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayasanlorenzo_2e8719d6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23069
      sha256: "459c73e7cb684b4f27134c967f2c5853242de93f0c1436e9e78b7c5a7b688f21"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayasanlorenzo_2e8719d6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 63411
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayasanlorenzo_2e8719d6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24551
      sha256: "09957b2b653e3fa4fcfeb9a8ec532c85e1cdcb11b316116a8f8769e782d66ad0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayasanlorenzo_2e8719d6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayasanlorenzo_2e8719d6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayasanlorenzo_2e8719d6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.696284, -16.571414, -62.531868, -15.842233]
---

# Área Natural de Manejo Integrado Municipal Serranía San Lorenzo - GAM San Javier

Información geográfica del Área Natural de Manejo Integrado Municipal Serranía San Lorenzo, creada mediante Ley Autonómica Municipal de Nº 197/2021 de fecha 16 de marzo de 2021. Tiene el propósito de conservar los bosques y la biodiversidad, considerados de vital importancia para asegurar las áreas de recarga hídrica y fuentes de provisión de agua para consumo humano y para la producción en las comunidades indígenas, predios privados y el centro poblado de San Javier.

## Ficha técnica

- **Capa original:** `geonode:mmayasanlorenzo_2e8719d6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmayasanlorenzo_2e8719d6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayasanlorenzo_2e8719d6)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-62.696284, -16.571414, -62.531868, -15.842233]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayasanlorenzo_2e8719d6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmayasanlorenzo_2e8719d6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayasanlorenzo_2e8719d6`).
[^metadata]: Metadatos de geonode:mmayasanlorenzo_2e8719d6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayasanlorenzo_2e8719d6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayasanlorenzo_2e8719d6/datapackage.json`).
