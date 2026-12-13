---
type: "Dataset"
title: "Proyectos de construcción de viviendas solidarias (2012)"
description: "Distribución geográfica de puntos geodésicos (estándar WGS84) que corresponden al punto (medio) referencial de áreas donde se edifican las viviendas solidarias a cargo de la Agencia Estatal de Vivienda, institución pública descentralizada que tiene como finalidad diseñar y ejecutar programas y/o pr…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd/metadata.json"
    title: "Metadatos de geonode:proyectos_agencia_estatal_de_vivienda_8f28c2cd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos de construcción de viviendas solidarias (2012)"
    alt_label:
      - "geonode:proyectos_agencia_estatal_de_vivienda_8f28c2cd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19343
      sha256: "2ee6f04b406de8dd4416d5efc5584d9964e3917405a3c07007c2ac54cbfae91f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90398
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36324
      sha256: "f0ebc8a0d3d7947bf61666aaca9167e714d30d283e06a52a05a6987a63fb9eaa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.511174, -22.016157, -57.798056, -10.822778]
---

# Proyectos de construcción de viviendas solidarias (2012)

Distribución geográfica de puntos geodésicos (estándar WGS84) que corresponden al punto (medio) referencial de áreas donde se edifican las viviendas solidarias a cargo de la Agencia Estatal de Vivienda, institución pública descentralizada que tiene como finalidad diseñar y ejecutar programas y/o proyectos estatales de vivienda y hábitat para “vivir bien”. Elaborado por la Agencia Estatal de Vivienda (AE Vivienda) con datos actualizados a diciembre de 2012 insertados en las bases de datos correspondientes.

## Ficha técnica

- **Capa original:** `geonode:proyectos_agencia_estatal_de_vivienda_8f28c2cd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 141
- **Extensión WGS84:** `[-69.511174, -22.016157, -57.798056, -10.822778]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd`).
[^metadata]: Metadatos de geonode:proyectos_agencia_estatal_de_vivienda_8f28c2cd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_agencia_estatal_de_vivienda_8f28c2cd/datapackage.json`).
