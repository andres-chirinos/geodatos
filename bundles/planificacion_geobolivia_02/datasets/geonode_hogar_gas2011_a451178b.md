---
type: "Dataset"
title: "Hogares con Gas Licuado y/o Natural 2011, Bolivia"
description: "Información geoespacial del porcentaje de hogares que usan Gas Licuado y/o Gas Natural para cocinar, los departamentos con mayor porcentaje son: Santa Cruz, Cochabamba y La Paz, fue elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares 2011, a nivel departam…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hogar_gas2011_a451178b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hogar_gas2011_a451178b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_gas2011_a451178b/metadata.json"
    title: "Metadatos de geonode:hogar_gas2011_a451178b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_gas2011_a451178b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hogares con Gas Licuado y/o Natural 2011, Bolivia"
    alt_label:
      - "geonode:hogar_gas2011_a451178b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_hogar_gas2011_a451178b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hogar_gas2011_a451178b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450450
      sha256: "d7341e27fe7f71bd839048514a6d9f6c96afb51b8aac51b014ffb426460303ad"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hogar_gas2011_a451178b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248536
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hogar_gas2011_a451178b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180386
      sha256: "821bebaf718574e777641c01b459221e458f5d67ee5054b128beab383375e7bb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_gas2011_a451178b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_gas2011_a451178b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_gas2011_a451178b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Hogares con Gas Licuado y/o Natural 2011, Bolivia

Información geoespacial del porcentaje de hogares que usan Gas Licuado y/o Gas Natural para cocinar, los departamentos con mayor porcentaje son: Santa Cruz, Cochabamba y La Paz, fue elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares 2011, a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:hogar_gas2011_a451178b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_hogar_gas2011_a451178b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hogar_gas2011_a451178b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_gas2011_a451178b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hogar_gas2011_a451178b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hogar_gas2011_a451178b`).
[^metadata]: Metadatos de geonode:hogar_gas2011_a451178b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_gas2011_a451178b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_gas2011_a451178b/datapackage.json`).
