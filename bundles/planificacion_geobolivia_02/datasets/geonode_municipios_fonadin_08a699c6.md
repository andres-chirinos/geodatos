---
type: "Dataset"
title: "Municipios de intervención FONADIN, Bolivia (2020)"
description: "Información geoespacial de los 52 municipios donde interviene el Fondo Nacional de Desarrollo Integral (FONADIN), en base a los programas de apoyo: Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca (PAPS II) y programa de Apoyo Presupuestario Sectorial de Se…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_fonadin_08a699c6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_fonadin_08a699c6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_fonadin_08a699c6/metadata.json"
    title: "Metadatos de geonode:municipios_fonadin_08a699c6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_fonadin_08a699c6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios de intervención FONADIN, Bolivia (2020)"
    alt_label:
      - "geonode:municipios_fonadin_08a699c6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_fonadin_08a699c6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_fonadin_08a699c6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1104437
      sha256: "9e78f7134306ed5d96756aa1478a3366d7f5e16319d2eebe0e7108a66dd2d8dd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_fonadin_08a699c6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3126330
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_fonadin_08a699c6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 231155
      sha256: "c6e9558b5d177f5c2978fec06b2b4fdbcb813d27a89c23a8f63a75764fc7b185"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_fonadin_08a699c6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_fonadin_08a699c6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_fonadin_08a699c6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.115624, -19.085892, -64.234106, -14.922]
---

# Municipios de intervención FONADIN, Bolivia (2020)

Información geoespacial de los 52 municipios donde interviene el Fondo Nacional de Desarrollo Integral (FONADIN), en base a los programas de apoyo: Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca (PAPS II) y programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria APS-SA, abarcando 5 departamentos: La Paz Cochabamba, Oruro, Potosí y Chuquisaca. Información obtenida del FONADIN a diciembre del 2020

## Ficha técnica

- **Capa original:** `geonode:municipios_fonadin_08a699c6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_fonadin_08a699c6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_fonadin_08a699c6)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-68.115624, -19.085892, -64.234106, -14.922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_fonadin_08a699c6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_fonadin_08a699c6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_fonadin_08a699c6`).
[^metadata]: Metadatos de geonode:municipios_fonadin_08a699c6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_fonadin_08a699c6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_fonadin_08a699c6/datapackage.json`).
