---
type: "Dataset"
title: "Puesto de Control y Registro del SENASAG (2017)"
description: "Información geoespacial de los puestos de control y registro del Servicio Nacional de Sanidad Agropecuaria e Inocuidad Alimentaria (SENASAG) en el territorio nacional. Estos puestos de control son utilizados para realizar la protección sanitaria del patrimonio agropecuario y forestal a través de la…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puesto_control2017_2d6e594b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puesto_control2017_2d6e594b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puesto_control2017_2d6e594b/metadata.json"
    title: "Metadatos de geonode:puesto_control2017_2d6e594b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puesto_control2017_2d6e594b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puesto de Control y Registro del SENASAG (2017)"
    alt_label:
      - "geonode:puesto_control2017_2d6e594b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_puesto_control2017_2d6e594b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puesto_control2017_2d6e594b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6936
      sha256: "a7007c01296fbbd236fb0ef8fb6d57797b2bb5c59de201ca095d945beb39324a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puesto_control2017_2d6e594b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16727
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puesto_control2017_2d6e594b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25778
      sha256: "1965061ff72123efd68e180f44e0300ba2f5917ad65f60eda744066e55ed9a97"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puesto_control2017_2d6e594b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puesto_control2017_2d6e594b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puesto_control2017_2d6e594b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4446, -22.32302, -57.71082, -10.81116]
---

# Puesto de Control y Registro del SENASAG (2017)

Información geoespacial de los puestos de control y registro del Servicio Nacional de Sanidad Agropecuaria e Inocuidad Alimentaria (SENASAG) en el territorio nacional. Estos puestos de control son utilizados para realizar la protección sanitaria del patrimonio agropecuario y forestal a través de la inspección de los productos pecuarios y agrícolas. Elaborado por SENASAG y actualizado a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:puesto_control2017_2d6e594b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_puesto_control2017_2d6e594b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puesto_control2017_2d6e594b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-69.4446, -22.32302, -57.71082, -10.81116]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puesto_control2017_2d6e594b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puesto_control2017_2d6e594b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puesto_control2017_2d6e594b`).
[^metadata]: Metadatos de geonode:puesto_control2017_2d6e594b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puesto_control2017_2d6e594b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puesto_control2017_2d6e594b/datapackage.json`).
