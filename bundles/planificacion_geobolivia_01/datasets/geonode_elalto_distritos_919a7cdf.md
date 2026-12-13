---
type: "Dataset"
title: "Distritos Municipales El Alto (2015)"
description: "En el marco de la Ley 031 de Marco de Autonomías y Descentralización, y como instrumento aplicado a los espacios de planificación y gestión, la Distritación Municipal es el proceso de etapas sucesivas que busca organizar los distritos al interior del Municipio. La Distritación pretende accionar la…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_distritos_919a7cdf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_distritos_919a7cdf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_distritos_919a7cdf/metadata.json"
    title: "Metadatos de geonode:elalto_distritos_919a7cdf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_distritos_919a7cdf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Municipales El Alto (2015)"
    alt_label:
      - "geonode:elalto_distritos_919a7cdf"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_distritos_919a7cdf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_distritos_919a7cdf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19361
      sha256: "20f64c7ffe27ffbaa4eb1c179c8e7e784b3e7e439d97e9275ab5f180316b83ed"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_distritos_919a7cdf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55475
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_distritos_919a7cdf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35983
      sha256: "e86e6a9c3dc14662b9583fee0e3229f341939d01df9094d048d5ac3ababd16ac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_distritos_919a7cdf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_distritos_919a7cdf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_distritos_919a7cdf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.32013, -16.666984, -68.108265, -16.262662]
---

# Distritos Municipales El Alto (2015)

En el marco de la Ley 031 de Marco de Autonomías y Descentralización, y como instrumento aplicado a los espacios de planificación y gestión, la Distritación Municipal es el proceso de etapas sucesivas que busca organizar los distritos al interior del Municipio. La Distritación pretende accionar la participación conjunta y coordinada del Gobierno Autónomo Municipal, las organizaciones comunitarias, los sectores de salud, educación y todos los estantes y habitantes del Municipio. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_distritos_919a7cdf`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_distritos_919a7cdf`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_distritos_919a7cdf)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-68.32013, -16.666984, -68.108265, -16.262662]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_distritos_919a7cdf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_distritos_919a7cdf) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_distritos_919a7cdf`).
[^metadata]: Metadatos de geonode:elalto_distritos_919a7cdf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_distritos_919a7cdf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_distritos_919a7cdf/datapackage.json`).
